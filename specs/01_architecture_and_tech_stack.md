# Specification 01: System Architecture & Tech Stack

This document defines the high-level system architecture, chosen technology stack, and directory structure for the Medical Information Assistant (MIA) RAG project.

---

## 1. System Architecture

The Medical Information Assistant uses a Retrieval-Augmented Generation (RAG) pattern to ground LLM responses in trusted, pre-vetted medical documents.

### Query & Response Flow Diagram

```
                       ┌────────────────────────┐
                       │       User Query       │
                       │ (e.g. "I have fever")  │
                       └───────────┬────────────┘
                                   │
                                   ▼
                       ┌────────────────────────┐
                       │  Embedding Generation  │
                       │ (BAAI/bge-small-en-v1) │
                       └───────────┬────────────┘
                                   │
                                   ▼
                       ┌────────────────────────┐
                       │ Vector Database Search │
                       │    (FAISS Index)       │
                       └───────────┬────────────┘
                                   │
                                   ├─► [Top-k Context Chunks]
                                   ▼
                       ┌────────────────────────┐
                       │    Prompt Template     │
                       │ (System + Context + Q) │
                       └───────────┬────────────┘
                                   │
                                   ▼
                        ┌────────────────────────┐
                        │        Groq LLM        │
                        │   (gpt-oss/120b API)   │
                        └───────────┬────────────┘
                                    │
                                    ▼
                        ┌────────────────────────┐
                        │ Grounded Medical Resp. │
                        │   (with Citations)     │
                        └────────────────────────┘
```

---

## 2. Technology Stack

To optimize performance while using free and locally run tools where possible, the following stack is selected:

*   **Programming Language:** Python 3.10+
*   **Orchestration Framework:** LangChain (free and open-source)
*   **Embedding Model:** `BAAI/bge-small-en-v1.5` run locally via the Python `sentence-transformers` library (100% free, run locally on CPU/GPU)
*   **Vector Database:** FAISS (Facebook AI Similarity Search) via the `faiss-cpu` or `faiss-gpu` Python package (100% free, run locally)
*   **Large Language Model (LLM):** Groq API (Developer Free Tier, utilizing the `gpt-oss/120b` model), requiring a Groq API Key and internet access
*   **Frontend UI:** Streamlit (free and open-source python framework)

---

## 3. Directory Layout

The workspace should be structured as follows:

```text
medical-rag/
│
├── data/                       # Ground truth medical documents
│   ├── guidelines/             # General medical guidelines
│   ├── diseases/               # Factsheets on specific diseases
│   ├── symptoms/               # Factsheets on symptoms
│   ├── medicines/              # Educational details on medicines (uses/side-effects)
│   └── first_aid/              # First aid instructions
│
├── vectorstore/                # Local storage for FAISS index binary files
│   ├── index.faiss
│   └── index.pkl
│
├── app.py                      # Streamlit frontend application
├── ingest.py                   # Data loading, chunking, embedding, and FAISS indexing
├── rag.py                      # RAG logic (Search + Prompting + LLM call)
├── prompt.py                   # Prompts and safety templates
├── utils.py                    # Helper functions (session state, logger, formatting)
├── requirements.txt            # Python dependencies
└── README.md                   # Project description and setup guide
```
