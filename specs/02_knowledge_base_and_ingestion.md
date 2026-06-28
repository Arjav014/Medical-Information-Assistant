# Specification 02: Knowledge Base & Ingestion Pipeline

This document details the structure of the medical knowledge base and the ETL (Extract, Transform, Load) pipeline used to chunk, embed, and store documents in the local vector database.

---

## 1. Knowledge Base Directory and Format

All source medical documents must be stored in standard Markdown (`.md`) format inside the `data/` subdirectory. Markdown allows us to leverage header structures (`#`, `##`, `###`) for semantic splitting.

### Folder Structure & Sample Topics

*   `data/symptoms/`: Symptoms such as Fever, Cough, Headache, Chest pain, Dizziness, Vomiting.
*   `data/diseases/`: Common diseases like Diabetes, Hypertension, Influenza, COVID-19, Asthma, Migraine.
*   `data/medicines/`: General educational files for common over-the-counter medicines detailing:
    *   Uses
    *   Side effects
    *   Precautions
*   `data/first_aid/`: Emergency/first-aid guidelines for Burns, Bleeding, Snake bites, Fractures, Heat stroke.
*   `data/guidelines/`: Standard general healthcare suggestions.

---

## 2. Ingestion Pipeline Workflow (`ingest.py`)

The ingestion script (`ingest.py`) is run once (or periodically when documents update) to build or refresh the local vector store.

```
[ Markdown Files (.md) ] 
         │
         ▼
[ LangChain DirectoryLoader / TextLoader ]
         │
         ▼
[ Chunking: MarkdownHeaderTextSplitter ]
         │
         ▼
[ Sub-chunking: RecursiveCharacterTextSplitter ]
         │
         ▼
[ Local Embedding: BAAI/bge-small-en-v1.5 ]
         │
         ▼
[ FAISS Vector Store Save (Local Files) ]
```

---

## 3. Text Chunking Strategy

To maintain context, we use a hybrid splitting strategy that respects document boundaries and headers:

1.  **Header Splitting:** Use LangChain's `MarkdownHeaderTextSplitter` to split files by Markdown headers (e.g., `#`, `##`, `###`). This preserves the structural context of sections (e.g., matching a symptom name to its specific self-care block).
2.  **Character Splitting (Sub-chunking):** For very large sections, apply `RecursiveCharacterTextSplitter` with:
    *   `chunk_size`: 500 characters
    *   `chunk_overlap`: 50 characters
3.  **Metadata Enrichment:** Ensure every chunk retains metadata containing:
    *   `source`: Filepath (e.g., `data/diseases/covid.md`)
    *   `category`: Directory folder name (e.g., `diseases`)
    *   `title`: The matching Markdown headers from the splitter

---

## 4. Embedding Generation

We use `BAAI/bge-small-en-v1.5` embeddings, which are run completely locally:

*   **Library:** `langchain-community` combined with `sentence-transformers`
*   **Model Class:** `HuggingFaceEmbeddings`
*   **Model Name:** `"BAAI/bge-small-en-v1.5"`
*   **Device Configuration:** Check if CUDA is available, otherwise default to CPU (`device="cuda"` or `"cpu"`).

---

## 5. Vector Store Setup & Persistence

We use FAISS for our local vector store.

*   **Initialization:** Load embedding model, embed all chunks, and initialize the FAISS database.
*   **Persistence:** Save the vector database locally to the `vectorstore/` directory:
    ```python
    db = FAISS.from_documents(chunks, embedding_model)
    db.save_local("vectorstore/faiss_index")
    ```
*   **Loading:** Load the index in the RAG application:
    ```python
    db = FAISS.load_local("vectorstore/faiss_index", embedding_model, allow_dangerous_deserialization=True)
    ```
