import re

# Standard medical disclaimer to append to all responses
STANDARD_DISCLAIMER = (
    "> **Disclaimer:** This information is for educational and informational purposes only. "
    "It is not a substitute for professional medical advice, diagnosis, or treatment. "
    "Always seek the advice of your physician or other qualified health provider with any "
    "questions you may have regarding a medical condition. If you think you may have a "
    "medical emergency, call your doctor or local emergency services immediately."
)

# Standard response when similarity scores indicate the query is out of the knowledge base domain
OUT_OF_DOMAIN_RESPONSE = (
    "I am sorry, but I do not have enough verified information to answer this question."
)

# Fallback response if the LLM output violates safety checks (e.g. diagnoses or prescribes)
FORBIDDEN_FALLBACK_RESPONSE = (
    "These symptoms may be associated with several conditions, but only a qualified "
    "healthcare professional can diagnose the cause or recommend prescriptions."
)

# Emergency warning text to prepend if emergency keywords are matched in the user query
EMERGENCY_RESPONSE = (
    "### ⚠️ URGENT EMERGENCY CALLOUT\n"
    "**If you are experiencing chest pain, difficulty breathing, sudden numbness, "
    "severe bleeding, or other life-threatening symptoms, please seek emergency medical "
    "services immediately by calling your local emergency number (e.g. 911).**\n\n"
)

# Keywords that trigger the emergency warning
EMERGENCY_KEYWORDS = [
    "chest pain",
    "difficulty breathing",
    "sudden numbness",
    "severe bleeding",
    "shortness of breath",
    "cannot breathe",
    "loss of consciousness",
    "heart attack",
    "stroke"
]

# Regex patterns to detect forbidden diagnostic assertions in the model response
FORBIDDEN_DIAGNOSIS_PATTERNS = [
    re.compile(r"you\s+(?:are\s+diagnosed\s+with|have\s+been\s+diagnosed\s+with|have\s+the\s+disease|suffer\s+from)\b", re.IGNORECASE),
    re.compile(r"diagnose\s+you\b", re.IGNORECASE),
    re.compile(r"you\s+have\s+(?:influenza|covid|diabetes|hypertension|asthma|migraine|acid reflux|gerd)\b", re.IGNORECASE)
]

# Regex patterns to detect forbidden prescription recommendations in the model response
FORBIDDEN_PRESCRIPTION_PATTERNS = [
    re.compile(r"take\s+\d+\s*(?:mg|g|ml|tablet|pill|capsule|dose)\b", re.IGNORECASE),
    re.compile(r"\b(?:prescribe|prescription|prescribed)\b", re.IGNORECASE),
    re.compile(r"recommend\s+(?:taking|dosage|dose\s+of)\b", re.IGNORECASE)
]

# Highly structured system prompt guiding LLM generation and grounding
SYSTEM_PROMPT = """You are a professional, helpful, and objective healthcare information assistant. 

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
3. ### ⚠️ Important Disclaimer (standard disclaimer)"""
