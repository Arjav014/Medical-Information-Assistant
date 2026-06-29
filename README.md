# 🏥 Medical Information Assistant (MIA)

MIA is a professional, helpful, and objective healthcare information assistant that utilizes **Retrieval-Augmented Generation (RAG)** to ground Large Language Model (LLM) responses in trusted, pre-vetted medical reference documents.

---

## 🌟 Key Features

*   **RAG-Grounded Answers:** Answers user questions strictly based on curated medical reference files, minimizing hallucinations.
*   **Hybrid Search Retrieval:** Combines BM25 lexical search and FAISS vector semantic search using an `EnsembleRetriever`.
*   **Contextual Reranking:** Employs a cross-encoder model (`cross-encoder/ms-marco-MiniLM-L-6-v2`) to rank retrieved documents and select the most relevant chunks.
*   **Safety Guardrails & Compliance:**
    *   **Emergency Classifier:** Identifies life-threatening emergency symptoms immediately and redirects users to urgent care.
    *   **Post-generation Safety Filter:** Uses regular expression patterns to block unauthorized medical diagnoses or drug prescriptions, falling back to safe self-care instructions.
    *   **Standard Medical Disclaimer:** Appends a standard liability warning to all non-emergency responses.
*   **Healthcare UI Frontend:** A beautiful, responsive interface built with Streamlit featuring responsive layouts, custom medical themes, search history, and self-care recommendation cards.

---

## 📂 Project Structure

```text
medical-rag/
│
├── data/                       # Ground-truth medical documents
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
├── app.py                      # Streamlit frontend application (UI)
├── ingest.py                   # Data ingestion pipeline (chunking, embedding, indexing)
├── rag.py                      # Core RAG logic (Search + Prompting + LLM calling + Safety filters)
├── prompt.py                   # Prompts, disclaimer text, and safety patterns
├── utils.py                    # Helper functions (logging, environment variables)
├── requirements.txt            # Python package requirements (for pip install)
└── README.md                   # Project description and setup guide (this file)
```

---

## ⚙️ Setup & Prerequisites

### 1. Requirements & Tools
- **Python 3.10+** (designed and tested with Python 3.10 to 3.14).
- A **Groq API Key** (requires a free Groq account to call the LLM backend).
- Either `uv` (recommended fast Python package manager) or standard `pip`/`venv`.

### 2. Environment Configuration
Create a `.env` file in the root directory of the project and define your Groq API key:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### 3. Installation

#### Option A: Using `uv` (Recommended)
`uv` is a modern and extremely fast Python package manager that reads `pyproject.toml` directly.
```bash
# Install dependencies and sync the virtual environment
uv sync
```

#### Option B: Using Standard `pip` and `venv`
```bash
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install the dependencies
pip install -r requirements.txt
```

---

## 🚀 How to Run the Project

Running the project requires a simple two-step process: **Data Ingestion** followed by **Launching the Frontend App**.

### Step 1: Run Data Ingestion
Before launching the application, you must parse the medical files in the `data/` folder and index them into the local vector database.

*   Ensure your markdown source files are organized under `data/`.
*   Run the ingestion script:

**Using `uv`:**
```bash
uv run ingest.py
```

**Using standard python:**
```bash
python ingest.py
```

This script will read the documents, perform header-based splitting, generate embeddings using the local `BAAI/bge-small-en-v1.5` model, and save the index files in the `vectorstore/` directory.

### Step 2: Start the Streamlit Application
Launch the Streamlit web server to interact with the assistant.

**Using `uv`:**
```bash
uv run streamlit run app.py
```

**Using standard python:**
```bash
streamlit run app.py
```

### Step 3: Access the UI
Open your web browser and navigate to the address shown in your terminal (usually **`http://localhost:8501`**).

---

## 📖 Specifications & Design Documents
For more details on the specific architectural components, data chunking strategies, and safety configurations, refer to the files in the `specs/` directory:
- [01 Architecture & Tech Stack](file:///d:/Projects/MIA/specs/01_architecture_and_tech_stack.md)
- [02 Knowledge Base & Ingestion](file:///d:/Projects/MIA/specs/02_knowledge_base_and_ingestion.md)
- [03 Retrieval & Search](file:///d:/Projects/MIA/specs/03_retrieval_and_search.md)
- [04 LLM Generation & Safety](file:///d:/Projects/MIA/specs/04_llm_generation_and_safety.md)
- [05 Frontend & UX](file:///d:/Projects/MIA/specs/05_frontend_and_user_experience.md)
