# Specification 06: Future Roadmap & Stretch Goals

This document describes the long-term vision, advanced features, and experimental capabilities planned for future iterations of the Medical Information Assistant.

---

## 1. Multimodal Extensions

To make the assistant more interactive and useful in physical situations, we plan to support visual inputs:

### A. Medicine Scanner
*   **Workflow:** User uploads a photo of a medicine box or strip -> OCR parses the drug name -> Retrieve uses, warnings, and side effects from the database.
*   **Technologies:** Tesseract OCR, Google Cloud Vision API, or a multimodal LLM (e.g., Llama 3.2 Vision on Groq).

### B. Visual Diagnosis Aid
*   **Workflow:** User uploads an image of a skin rash, insect bite, or minor burn -> Multimodal LLM (e.g., Llama 3.2 Vision on Groq) processes the image -> Relevant medical guidelines are retrieved -> Assistant explains self-care and severity.
*   **Safety Restriction:** The system must highlight that visual analysis is highly experimental and can never replace a dermatologist/doctor.

---

## 2. Voice Assistant Integration

For elderly users or emergency situations where typing is difficult, a hands-free voice mode will be introduced.

*   **Speech-to-Text (STT):** OpenAI Whisper API or Google Speech-to-Text.
*   **Text-to-Speech (TTS):** gTTS (Google Text-to-Speech) or ElevenLabs API for realistic voice generation.
*   **Interface:** A simple microphone button in the Streamlit UI.

---

## 3. Localization & Multi-Language Support

Healthcare access must be inclusive. We will support local languages:

*   **Translation Layer:** Implement automatic translation of queries and answers, or use multilingual models (like Llama 3 on Groq) that can interpret queries in Hindi, Gujarati, Tamil, Spanish, etc., and retrieve translation-grounded information.
*   **Multilingual Embeddings:** Migrate to a multilingual vector embedding model (e.g., `sentence-transformers/LaBSE` or `cohere.embed-multilingual-v3.0`).

---

## 4. Location-Based Hospital & Pharmacy Finder

In urgent or emergency cases, the assistant should suggest local help:

*   **API:** Integration with Google Maps API or OpenStreetMap API.
*   **Workflow:** Prompt user for location (or fetch GPS) -> Search and list nearby:
    *   Emergency rooms / Hospitals
    *   24/7 Pharmacies
    *   Primary care clinics

---

## 5. Advanced RAG Architectures (Stretch Goals)

*   **GraphRAG:** Implement Knowledge Graphs (using Neo4j) to represent relationships between symptoms, diseases, and medicines.
*   **Multi-Query Retrieval & Rewriting:** Rewrite user symptom queries into multiple technical search queries (e.g., converting "throat hurt" to "pharyngitis", "sore throat") to search the vector database more comprehensively.
*   **Medical Ontology Integration:** Map user symptoms and matched documents directly to standard medical codes (SNOMED CT, UMLS, ICD-10) to verify accuracy.
