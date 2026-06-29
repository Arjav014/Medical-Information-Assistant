import os
import sys
from pathlib import Path
import torch
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
VECTORSTORE_DIR = BASE_DIR / "vectorstore" / "faiss_index"

def test_query(db, query, k=3):
    print(f"\n{'='*60}")
    print(f"QUERY: '{query}'")
    print(f"{'='*60}")
    
    # Perform similarity search
    try:
        results = db.similarity_search(query, k=k)
        for i, doc in enumerate(results, 1):
            print(f"\n[Result {i}]")
            print(f"  Source:   {doc.metadata.get('source')}")
            print(f"  Category: {doc.metadata.get('category')}")
            print(f"  Title:    {doc.metadata.get('title')}")
            content_snippet = doc.page_content.strip().replace('\n', ' ')
            if len(content_snippet) > 200:
                content_snippet = content_snippet[:200] + "..."
            print(f"  Content:  {content_snippet}")
    except Exception as e:
        print(f"Error during search: {e}")

def main():
    print("Loading embedding model BAAI/bge-small-en-v1.5...")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")
    
    try:
        embedding_model = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5",
            model_kwargs={"device": device}
        )
    except Exception as e:
        print(f"Failed to load embedding model: {e}")
        sys.exit(1)

    print(f"Loading FAISS index from {VECTORSTORE_DIR}...")
    if not VECTORSTORE_DIR.exists():
        print(f"Error: FAISS index directory not found at {VECTORSTORE_DIR}")
        sys.exit(1)

    try:
        db = FAISS.load_local(
            str(VECTORSTORE_DIR),
            embedding_model,
            allow_dangerous_deserialization=True
        )
        print("FAISS index loaded successfully!")
    except Exception as e:
        print(f"Failed to load FAISS index: {e}")
        sys.exit(1)

    # Sample queries to test different categories
    test_query(db, "symptoms of fever and how to treat it", k=2)
    test_query(db, "what is metformin used for and its side effects", k=2)
    test_query(db, "how to perform first aid for severe bleeding", k=2)

if __name__ == "__main__":
    main()
