# Medical Information Assistant (MIA)

MIA is a professional, helpful, and objective healthcare information assistant that utilizes Retrieval-Augmented Generation (RAG) to ground LLM responses in trusted, pre-vetted medical documents.

## Project Structure

- `data/`: Guidelines, diseases, symptoms, medicines, first aid reference documents.
- `vectorstore/`: Saved FAISS vector index files.
- `app.py`: Streamlit frontend application.
- `ingest.py`: Data ingestion pipeline (chunking, embedding, indexing).
- `rag.py`: Core RAG retrieval and response generation logic.
- `prompt.py`: System prompt templates and safety guardrails.
- `utils.py`: Helper functions.
- `pyproject.toml` / `.python-version`: Configuration for the `uv` tool.
- `requirements.txt`: Python package requirements.
