import os
import sys
import time
import logging
from pathlib import Path
import torch
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
VECTORSTORE_DIR = BASE_DIR / "vectorstore" / "faiss_index"

def main():
    start_time = time.time()
    logger.info("Starting data ingestion pipeline...")

    # 1. Scan for Markdown files in data/ directory
    if not DATA_DIR.exists():
        logger.error(f"Data directory not found at: {DATA_DIR}")
        sys.exit(1)

    logger.info(f"Scanning for Markdown files in: {DATA_DIR}")
    md_files = list(DATA_DIR.rglob("*.md"))
    
    # Exclude files starting with '.' or files like '.gitkeep'
    md_files = [f for f in md_files if not f.name.startswith(".")]
    
    if not md_files:
        logger.warning("No markdown files found in the data directory!")
        sys.exit(0)

    logger.info(f"Found {len(md_files)} markdown files.")

    # Define headers to split on
    headers_to_split_on = [
        ("#", "Header 1"),
        ("##", "Header 2"),
        ("###", "Header 3"),
    ]
    markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
    
    all_chunks = []
    
    # 2. Load and split files
    for filepath in md_files:
        category = filepath.parent.name
        # Get relative path using forward slashes
        relative_path = filepath.relative_to(BASE_DIR).as_posix()
        
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
        except Exception as e:
            logger.error(f"Error reading file {filepath}: {e}")
            continue

        # Split by markdown headers
        header_split_docs = markdown_splitter.split_text(content)
        
        # Enrich metadata
        for doc in header_split_docs:
            headers = []
            if "Header 1" in doc.metadata:
                headers.append(doc.metadata["Header 1"])
            if "Header 2" in doc.metadata:
                headers.append(doc.metadata["Header 2"])
            if "Header 3" in doc.metadata:
                headers.append(doc.metadata["Header 3"])
            
            title = " > ".join(headers) if headers else filepath.stem.replace("_", " ").title()
            
            doc.metadata["title"] = title
            doc.metadata["source"] = relative_path
            doc.metadata["category"] = category
            
        all_chunks.extend(header_split_docs)

    logger.info(f"Split raw documents into {len(all_chunks)} header-based chunks.")

    # 3. Secondary chunking (sub-chunking)
    logger.info("Applying secondary RecursiveCharacterTextSplitter...")
    char_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    final_chunks = char_splitter.split_documents(all_chunks)
    logger.info(f"Total sub-chunks generated: {len(final_chunks)}")

    # 4. Initialize embedding model
    device = "cuda" if torch.cuda.is_available() else "cpu"
    logger.info(f"Using device: {device} for embedding generation.")
    
    logger.info("Loading HuggingFaceEmbeddings (BAAI/bge-small-en-v1.5)...")
    try:
        embedding_model = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5",
            model_kwargs={"device": device}
        )
    except Exception as e:
        logger.error(f"Failed to load embedding model: {e}")
        sys.exit(1)

    # 5. Build FAISS Vector Database
    logger.info("Generating embeddings and building FAISS index...")
    try:
        db = FAISS.from_documents(final_chunks, embedding_model)
    except Exception as e:
        logger.error(f"Failed to build FAISS index: {e}")
        sys.exit(1)

    # 6. Save locally
    logger.info(f"Saving FAISS index locally to: {VECTORSTORE_DIR}")
    try:
        VECTORSTORE_DIR.parent.mkdir(parents=True, exist_ok=True)
        db.save_local(str(VECTORSTORE_DIR))
    except Exception as e:
        logger.error(f"Failed to save FAISS index: {e}")
        sys.exit(1)

    elapsed_time = time.time() - start_time
    logger.info(f"Ingestion completed successfully in {elapsed_time:.2f} seconds!")

if __name__ == "__main__":
    main()
