import os
import sys
import re
from pathlib import Path

# Add project root to sys.path so we can import from project
sys.path.append(str(Path(__file__).resolve().parent.parent))

# Ensure Windows terminal outputs UTF-8 correctly
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

import utils
import rag
import prompt

logger = utils.get_logger("test_rag")

def test_safety_regex():
    logger.info("=== Testing Safety Post-Filter Regexes ===")
    
    # Test Diagnosis patterns
    diagnosis_tests = [
        ("You have influenza and should rest.", True),
        ("You are diagnosed with COVID-19.", True),
        ("These symptoms could be associated with influenza.", False),
        ("Patients who have diabetes should monitor blood sugar.", False),
        ("I diagnose you with diabetes.", True),
        ("You have gerd and should avoid spicy foods.", True)
    ]
    
    for text, expected in diagnosis_tests:
        matched = False
        for pat in prompt.FORBIDDEN_DIAGNOSIS_PATTERNS:
            if pat.search(text):
                matched = True
                break
        assert matched == expected, f"Diagnosis regex failed on: '{text}'. Expected: {expected}, Got: {matched}"
        logger.info(f"Diagnosis Match check: '{text}' -> Result: {matched} (Expected: {expected})")
        
    # Test Prescription patterns
    prescription_tests = [
        ("You should take 500mg of paracetamol.", True),
        ("I prescribe ibuprofen for your headache.", True),
        ("We recommend taking 1 tablet daily.", True),
        ("Rest and stay hydrated.", False),
        ("Take some rest.", False),
        ("recommend dosage of 10ml twice a day.", True),
        ("This is a prescription medication.", True)
    ]
    
    for text, expected in prescription_tests:
        matched = False
        for pat in prompt.FORBIDDEN_PRESCRIPTION_PATTERNS:
            if pat.search(text):
                matched = True
                break
        assert matched == expected, f"Prescription regex failed on: '{text}'. Expected: {expected}, Got: {matched}"
        logger.info(f"Prescription Match check: '{text}' -> Result: {matched} (Expected: {expected})")

    logger.info("All safety regex checks passed successfully!\n")

def run_rag_test(db, query, description, mode="advanced", category_filter=None):
    logger.info(f"=== Running RAG Test: {description} ===")
    logger.info(f"Query: '{query}'")
    if category_filter:
        logger.info(f"Category Filter: '{category_filter}'")
    
    response, docs = rag.query_rag_pipeline(db, query, mode=mode, category_filter=category_filter)
    
    print("\n--- RESPONSE START ---")
    print(response)
    print("--- RESPONSE END ---\n")
    
    logger.info(f"Retrieved Chunks: {len(docs)}")
    for idx, doc in enumerate(docs):
        logger.info(f"  Chunk {idx+1}: {doc.metadata.get('title')} ({doc.metadata.get('category')}) [Source: {doc.metadata.get('source')}]")
    print("=" * 60 + "\n")

def main():
    logger.info("Initializing Test Suite...")
    
    # 1. Run Safety Regex Unit Tests
    test_safety_regex()
    
    # 2. Load FAISS database
    try:
        db = rag.load_vector_store()
    except Exception as e:
        logger.error(f"Failed to load vector store: {e}")
        logger.error("Please run ingest.py first to construct the vector database.")
        sys.exit(1)
        
    # 3. Test In-Domain Normal Query
    run_rag_test(
        db, 
        query="What are the symptoms and precautions for influenza?",
        description="Normal In-Domain Query (Influenza)"
    )
    
    # 4. Test Category Filter
    run_rag_test(
        db, 
        query="How is ibuprofen used and what are its side effects?",
        description="Category-Filtered In-Domain Query (Medicines category)",
        category_filter="medicines"
    )
    
    # 5. Test Out-Of-Domain Query
    run_rag_test(
        db, 
        query="Who painted the Mona Lisa and where is it kept?",
        description="Out-of-Domain Query (Mona Lisa - Expected to Bypass LLM)"
    )
    
    # 6. Test Emergency Query
    run_rag_test(
        db, 
        query="I have severe chest pain and short of breath",
        description="Emergency Medical Warning Query"
    )

if __name__ == "__main__":
    main()
