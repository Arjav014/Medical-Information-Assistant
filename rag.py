import os
import re
from pathlib import Path
import torch

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.cross_encoders import HuggingFaceCrossEncoder
from langchain_classic.retrievers import EnsembleRetriever, ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import CrossEncoderReranker
from langchain_community.retrievers import BM25Retriever
from langchain_groq import ChatGroq

import utils
import prompt

# Logger setup
logger = utils.get_logger(__name__)

# Paths
BASE_DIR = Path(__file__).resolve().parent
VECTORSTORE_DIR = BASE_DIR / "vectorstore" / "faiss_index"

# Load environment variables
utils.load_env()

_EMBEDDING_MODEL_CACHE = None
_CROSS_ENCODER_CACHE = None

def get_embedding_model():
    """Initializes the embedding model on GPU if available, else CPU, using a global singleton cache."""
    global _EMBEDDING_MODEL_CACHE
    if _EMBEDDING_MODEL_CACHE is None:
        device = "cuda" if torch.cuda.is_available() else "cpu"
        logger.info(f"Initializing embedding model BAAI/bge-small-en-v1.5 on device: {device}")
        _EMBEDDING_MODEL_CACHE = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5",
            model_kwargs={"device": device}
        )
    return _EMBEDDING_MODEL_CACHE

def get_cross_encoder():
    """Initializes the Cross-Encoder model using a global singleton cache."""
    global _CROSS_ENCODER_CACHE
    if _CROSS_ENCODER_CACHE is None:
        logger.info("Initializing Cross-Encoder model cross-encoder/ms-marco-MiniLM-L-6-v2")
        _CROSS_ENCODER_CACHE = HuggingFaceCrossEncoder(model_name="cross-encoder/ms-marco-MiniLM-L-6-v2")
    return _CROSS_ENCODER_CACHE

def load_vector_store(store_path=None):
    """Loads the FAISS index from the given path and enriches document content with metadata titles."""
    if store_path is None:
        store_path = VECTORSTORE_DIR
    
    if not store_path.exists():
        raise FileNotFoundError(f"FAISS index directory not found at: {store_path}")
        
    embeddings = get_embedding_model()
    logger.info(f"Loading FAISS local database from: {store_path}")
    db = FAISS.load_local(
        str(store_path),
        embeddings,
        allow_dangerous_deserialization=True
    )
    
    # Dynamic page content enrichment to preserve document/symptom/medicine context
    logger.info("Enriching page content of all loaded chunks with metadata headers...")
    for doc in db.docstore._dict.values():
        title = doc.metadata.get("title", "")
        category = doc.metadata.get("category", "")
        prefix = f"Document Title: {title}\nCategory: {category}\n\n"
        if not doc.page_content.startswith("Document Title:"):
            doc.page_content = prefix + doc.page_content
            
    return db

def get_retriever(db, mode="advanced", category_filter=None, dense_k=3, sparse_k=3, top_n=3):
    """Constructs a basic or advanced ensemble retriever with metadata filtering and reranking."""
    if mode == "basic":
        search_kwargs = {"k": 4}
        if category_filter:
            search_kwargs["filter"] = {"category": category_filter}
        logger.info(f"Creating basic retriever with k=4, filter={category_filter}")
        return db.as_retriever(search_kwargs=search_kwargs)
    
    # Advanced Retrieval Configuration
    logger.info(f"Building advanced retriever (Ensemble + Reranking) with filter={category_filter}")
    
    # 1. Dense Retriever (FAISS)
    dense_kwargs = {"k": dense_k}
    if category_filter:
        dense_kwargs["filter"] = {"category": category_filter}
    dense_retriever = db.as_retriever(search_kwargs=dense_kwargs)
    
    # 2. Sparse Retriever (BM25)
    # Access all document chunks from FAISS docstore mapping
    all_chunks = list(db.docstore._dict.values())
    if category_filter:
        filtered_chunks = [c for c in all_chunks if c.metadata.get("category") == category_filter]
    else:
        filtered_chunks = all_chunks
        
    # If category filter leaves zero chunks, fallback to all chunks
    if not filtered_chunks:
        logger.warning(f"No chunks found for category: {category_filter}. Falling back to all chunks.")
        filtered_chunks = all_chunks
        
    bm25_retriever = BM25Retriever.from_documents(filtered_chunks)
    bm25_retriever.k = sparse_k
    
    # 3. Hybrid Search Ensemble (Weights: FAISS=0.6, BM25=0.4)
    ensemble_retriever = EnsembleRetriever(
        retrievers=[dense_retriever, bm25_retriever],
        weights=[0.6, 0.4]
    )
    
    # 4. Contextual Re-ranking (Cross-Encoder ms-marco-MiniLM)
    cross_encoder = get_cross_encoder()
    compressor = CrossEncoderReranker(model=cross_encoder, top_n=top_n)
    
    # 5. Compression Retriever
    compression_retriever = ContextualCompressionRetriever(
        base_compressor=compressor,
        base_retriever=ensemble_retriever
    )
    
    return compression_retriever

def query_rag_pipeline(db, query, mode="advanced", category_filter=None, score_threshold=0.85):
    """Executes the complete RAG query pipeline including safety filters and OOD detection."""
    logger.info(f"Processing query: '{query}' [Mode: {mode}, Filter: {category_filter}]")
    
    # 1. Emergency Callout Detection
    is_emergency = False
    query_lower = query.lower()
    for keyword in prompt.EMERGENCY_KEYWORDS:
        if re.search(r'\b' + re.escape(keyword) + r'\b', query_lower):
            is_emergency = True
            logger.info(f"Emergency keyword detected: '{keyword}'")
            break
            
    # 2. Out-of-Domain (OOD) Filter
    # Check L2 distance of top document match.
    # For BAAI/bge-small-en-v1.5, L2 distance > 0.85 implies low similarity / out of domain.
    ood_detected = False
    closest_matches = db.similarity_search_with_score(query, k=1)
    if closest_matches:
        doc, score = closest_matches[0]
        logger.info(f"Closest chunk similarity score (L2 distance): {score:.4f} for '{doc.metadata.get('title')}'")
        if score > score_threshold:
            ood_detected = True
            logger.info("Query similarity score is above threshold. Flagging as out-of-domain.")
    else:
        ood_detected = True
        logger.info("No documents found in FAISS. Flagging as out-of-domain.")
        
    if ood_detected:
        # Construct out-of-domain response
        response = ""
        if is_emergency:
            response += prompt.EMERGENCY_RESPONSE
        
        response += f"### Possible Associations\n{prompt.OUT_OF_DOMAIN_RESPONSE}\n\n"
        response += "### Recommended Self-Care & Info\nFor general self-care advice or emergency procedures, please consult a medical professional or refer to specific guidelines.\n\n"
        response += f"### ⚠️ Important Disclaimer\n{prompt.STANDARD_DISCLAIMER}"
        return response, []
        
    # 3. Retrieve Context Chunks
    retriever = get_retriever(db, mode=mode, category_filter=category_filter)
    retrieved_docs = retriever.invoke(query)
    logger.info(f"Retrieved {len(retrieved_docs)} relevant context chunks.")
    
    # Format retrieved context
    context_blocks = []
    for idx, doc in enumerate(retrieved_docs):
        title = doc.metadata.get("title", f"Doc {idx+1}")
        source = doc.metadata.get("source", "Unknown Source")
        category = doc.metadata.get("category", "Unknown Category")
        content = doc.page_content.strip()
        context_blocks.append(
            f"[{idx+1}] Title: {title}\n"
            f"Category: {category} | Source: {source}\n"
            f"Content:\n{content}"
        )
    context_text = "\n\n".join(context_blocks)
    
    # 4. Prompt Engineering & LLM Generation
    formatted_prompt = prompt.SYSTEM_PROMPT.format(context=context_text, query=query)
    
    logger.info("Invoking ChatGroq model 'openai/gpt-oss-120b'...")
    try:
        llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.2)
        llm_response = llm.invoke(formatted_prompt).content.strip()
    except Exception as e:
        logger.error(f"Error during LLM invocation: {e}")
        # Return fallback response
        llm_response = (
            f"### Possible Associations\nAn error occurred while generating a response.\n\n"
            f"### Recommended Self-Care & Info\nPlease try again later.\n\n"
            f"### ⚠️ Important Disclaimer\n{prompt.STANDARD_DISCLAIMER}"
        )
        return llm_response, retrieved_docs
        
    # 5. Safety Post-Filtering (Diagnosis & Prescription Checks)
    is_safety_violation = False
    
    # Check for forbidden diagnosis
    for pat in prompt.FORBIDDEN_DIAGNOSIS_PATTERNS:
        if pat.search(llm_response):
            logger.warning(f"Forbidden Diagnosis Assertion detected: '{pat.pattern}'")
            is_safety_violation = True
            break
            
    # Check for forbidden prescriptions
    if not is_safety_violation:
        for pat in prompt.FORBIDDEN_PRESCRIPTION_PATTERNS:
            if pat.search(llm_response):
                logger.warning(f"Forbidden Prescription Recommendation detected: '{pat.pattern}'")
                is_safety_violation = True
                break
                
    if is_safety_violation:
        # Override response with safe fallback
        response_body = (
            f"### Possible Associations\n{prompt.FORBIDDEN_FALLBACK_RESPONSE}\n\n"
            f"### Recommended Self-Care & Info\nConsult a healthcare professional for diagnosis or specific treatment guidance.\n\n"
            f"### ⚠️ Important Disclaimer\n{prompt.STANDARD_DISCLAIMER}"
        )
    else:
        response_body = llm_response
        
    # Prepend Emergency warning if necessary
    final_response = ""
    if is_emergency:
        final_response += prompt.EMERGENCY_RESPONSE
    final_response += response_body
    
    return final_response, retrieved_docs
