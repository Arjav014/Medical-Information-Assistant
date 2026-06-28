# Specification 03: Retrieval & Search

This document specifies the retrieval strategies used by the Medical Information Assistant to locate relevant context chunks from the local FAISS vector store.

---

## 1. Vector Search (Basic Retriever)

The basic retriever performs a similarity search over the FAISS vector database.

*   **Metric:** Cosine similarity or L2 distance (built-in FAISS defaults).
*   **Top-K Chunks ($k$):** Retrieves the top 4 most similar chunks.
*   **Implementation:**
    ```python
    retriever = db.as_retriever(search_kwargs={"k": 4})
    ```

---

## 2. Advanced Retrieval (Phase 2 Improvements)

To ensure high-quality and complete answers while avoiding hallucinations, we implement the following advanced retrieval techniques:

### A. Metadata Filtering
*   **Concept:** Restrict retrieval to specific folders based on query context if needed (e.g. if the user selects "Medicines" category, only retrieve from `data/medicines/`).
*   **Implementation:** Utilize FAISS metadata filtering capabilities in the search arguments:
    ```python
    retriever = db.as_retriever(
        search_kwargs={"k": 4, "filter": {"category": "medicines"}}
    )
    ```

### B. Hybrid Search (Ensemble Retriever)
*   **Concept:** Combine semantic dense search (FAISS) with keyword-based sparse search (BM25) to catch both semantic meaning and specific medical jargon (e.g., specific drug names, exact symptom keywords).
*   **Libraries:** Use LangChain's `BM25Retriever` and `EnsembleRetriever`.
*   **Weighting:** Combine scores using Reciprocal Rank Fusion (RRF) with weights:
    *   FAISS Dense Retriever Weight: `0.6`
    *   BM25 Sparse Retriever Weight: `0.4`
*   **Implementation:**
    ```python
    from langchain.retrievers import EnsembleRetriever
    from langchain_community.retrievers import BM25Retriever

    bm25_retriever = BM25Retriever.from_documents(chunks)
    bm25_retriever.k = 3

    faiss_retriever = db.as_retriever(search_kwargs={"k": 3})

    ensemble_retriever = EnsembleRetriever(
        retrievers=[faiss_retriever, bm25_retriever],
        weights=[0.6, 0.4]
    )
    ```

### C. Re-ranking (Context Compression)
*   **Concept:** Retrieve a larger set of candidates (e.g., $k=10$) and re-rank them using a local Cross-Encoder model to select the top 3-4 most relevant chunks. This reduces LLM prompt size and noise.
*   **Model:** `cross-encoder/ms-marco-MiniLM-L-6-v2` (free, lightweight, runs locally).
*   **Implementation:**
    ```python
    from langchain.retrievers import ContextualCompressionRetriever
    from langchain.retrievers.document_compressors import CrossEncoderReranker
    from sentence_transformers import CrossEncoder

    model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
    compressor = CrossEncoderReranker(model=model, top_n=3)
    compression_retriever = ContextualCompressionRetriever(
        base_compressor=compressor, base_retriever=ensemble_retriever
    )
    ```

---

## 3. Retrieval Evaluation

To ensure retrieval quality, we evaluate the system on these metrics:

1.  **Retrieval Accuracy / Recall@K:** The percentage of times the correct medical document is within the retrieved chunks for a test set of user queries.
2.  **Context Relevance:** The proportion of retrieved text that is directly relevant to answering the query (evaluated using synthetic test pairs or LLM-as-a-judge).
