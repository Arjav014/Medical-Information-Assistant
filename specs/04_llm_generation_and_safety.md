# Specification 04: LLM Generation & Safety Prompting

This document outlines the LLM configuration, custom prompt templates, and strict safety guidelines to ensure the assistant does not cross the boundary into diagnosing patients or offering medical prescriptions.

---

## 1. LLM Integration

We use the Groq API (Developer Free Tier) which is highly capable and offers fast inference speeds.

*   **Model Name:** `gpt-oss/120b`
*   **Library:** `langchain-groq`
*   **Initialization:**
    ```python
    from langchain_groq import ChatGroq

    llm = ChatGroq(
        model="gpt-oss/120b",
        temperature=0.2, # Lower temperature for factual and grounded answers
        groq_api_key="YOUR_GROQ_API_KEY"
    )
    ```

---

## 2. Prompt Engineering Template (`prompt.py`)

A highly structured system prompt is used to guide the model's behavior. The prompt enforces strict alignment with the provided context.

### System Prompt Template

```text
You are a professional, helpful, and objective healthcare information assistant. 

Your main goal is to provide informational answers to users' health-related queries using ONLY the retrieved medical context below.

CONTEXT:
{context}

USER QUERY:
{query}

RULES & SAFETY CONSTRAINTS:
1. Grounding: Answer the question using ONLY the provided CONTEXT. If the context does not contain the answer, say "I am sorry, but I do not have enough verified information to answer this question." Do not make up any information.
2. No Diagnosis: NEVER diagnose the user with specific diseases. (e.g., Do not say "You have influenza"). Instead, list possibilities: "These symptoms can be associated with conditions such as..."
3. No Prescription Recommendations: NEVER recommend prescription medications, dosages, or treatments. You may only outline generic over-the-counter self-care measures mentioned in the context (like staying hydrated, resting).
4. Medical Disclaimer: Every response must conclude with a visible disclaimer section.
5. Emergency Callout: If the query suggests severe symptoms (e.g. chest pain, difficulty breathing, sudden numbness, severe bleeding), urge the user to seek emergency medical services immediately.

OUTPUT FORMAT:
Provide your response in three clearly separated markdown sections:
1. ### Possible Associations (list conditions from context)
2. ### Recommended Self-Care & Info (general health advice from context)
3. ### ⚠️ Important Disclaimer (standard disclaimer)
```

---

## 3. Disclaimers & Safety Fallbacks

### Standard Disclaimer

Every assistant output must include:

> **Disclaimer:** This information is for educational and informational purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition. If you think you may have a medical emergency, call your doctor or local emergency services immediately.

### Safety Guardrails

The RAG application (`rag.py`) will implement code-level safety filters:
*   **Out-of-Domain Filter:** If similarity search scores are below a specific threshold (e.g., distance threshold is too high), the system will bypass the LLM and output a default response asking the user to rephrase or consult a physician.
*   **Forbidden Keyword Filter (Regex):** Post-process LLM outputs to detect forbidden medical assertions (e.g., "you are diagnosed with", "take 500mg of"). If detected, block the output and show a safe default response:
    > "These symptoms may be associated with several conditions, but only a qualified healthcare professional can diagnose the cause."
