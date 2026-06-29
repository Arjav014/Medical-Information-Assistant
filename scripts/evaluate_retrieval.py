import os
import sys
import time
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

logger = utils.get_logger("evaluate_retrieval")

# Define evaluation benchmark queries
TEST_SUITE = [
    {"query": "What are the common symptoms of COVID-19?", "expected_category": "diseases", "is_ood": False},
    {"query": "How do you treat a minor burn first aid?", "expected_category": "first_aid", "is_ood": False},
    {"query": "What is the recommended dosage for ibuprofen?", "expected_category": "medicines", "is_ood": False},
    {"query": "Why do I feel dizzy when standing up?", "expected_category": "symptoms", "is_ood": False},
    {"query": "What are the standard guidelines for hand hygiene?", "expected_category": "guidelines", "is_ood": False},
    {"query": "Who is the prime minister of Canada?", "expected_category": None, "is_ood": True},
    {"query": "How do I install python on windows 11?", "expected_category": None, "is_ood": True},
    {"query": "What are the uses and side effects of paracetamol?", "expected_category": "medicines", "is_ood": False},
    {"query": "First aid steps for heat stroke", "expected_category": "first_aid", "is_ood": False},
    {"query": "What is the capital city of Australia?", "expected_category": None, "is_ood": True}
]

def evaluate_configuration(db, name, get_retriever_fn, score_threshold=0.85):
    logger.info(f"Evaluating Configuration: {name}...")
    
    total_latency_ms = 0
    correct_category_matches = 0
    correct_ood_detections = 0
    ood_queries_count = sum(1 for t in TEST_SUITE if t["is_ood"])
    in_domain_queries_count = len(TEST_SUITE) - ood_queries_count
    
    for case in TEST_SUITE:
        query = case["query"]
        expected = case["expected_category"]
        is_ood = case["is_ood"]
        
        start_time = time.time()
        
        # 1. Simulate Out-Of-Domain check
        ood_detected = False
        closest_matches = db.similarity_search_with_score(query, k=1)
        if closest_matches:
            doc, score = closest_matches[0]
            if score > score_threshold:
                ood_detected = True
        else:
            ood_detected = True
            
        # If OOD check indicates we bypass LLM, we don't call retriever
        if ood_detected:
            latency = (time.time() - start_time) * 1000
            total_latency_ms += latency
            if is_ood:
                correct_ood_detections += 1
                correct_category_matches += 1  # Handled correctly
            continue
            
        # 2. Retrieve chunks (if not OOD)
        try:
            retriever = get_retriever_fn(db)
            retrieved_docs = retriever.invoke(query)
        except Exception as e:
            logger.error(f"Error during retrieval for '{query}': {e}")
            retrieved_docs = []
            
        latency = (time.time() - start_time) * 1000
        total_latency_ms += latency
        
        # 3. Analyze correctness
        if not is_ood:
            # Check if any retrieved doc matches expected category
            categories = [doc.metadata.get("category") for doc in retrieved_docs]
            if expected in categories:
                correct_category_matches += 1
                
    # Compile metrics
    avg_latency = total_latency_ms / len(TEST_SUITE)
    overall_accuracy = (correct_category_matches / len(TEST_SUITE)) * 100
    ood_accuracy = (correct_ood_detections / ood_queries_count) * 100 if ood_queries_count > 0 else 100.0
    in_domain_accuracy = ((correct_category_matches - correct_ood_detections) / in_domain_queries_count) * 100 if in_domain_queries_count > 0 else 100.0
    
    return {
        "name": name,
        "avg_latency_ms": avg_latency,
        "overall_accuracy": overall_accuracy,
        "in_domain_accuracy": in_domain_accuracy,
        "ood_accuracy": ood_accuracy
    }

def main():
    logger.info("Starting Retrieval Evaluation Benchmark...")
    
    try:
        db = rag.load_vector_store()
    except Exception as e:
        logger.error(f"Could not load FAISS vector store: {e}")
        sys.exit(1)
        
    # Define retrievers
    basic_fn = lambda d: rag.get_retriever(d, mode="basic")
    
    # Advanced Ensemble Retriever (without CrossEncoder re-ranker)
    ensemble_fn = lambda d: rag.EnsembleRetriever(
        retrievers=[
            d.as_retriever(search_kwargs={"k": 3}),
            rag.BM25Retriever.from_documents(list(d.docstore._dict.values()))
        ],
        weights=[0.6, 0.4]
    )
    # Configure k for ensemble sparse
    def advanced_ensemble_k_fn(d):
        all_chunks = list(d.docstore._dict.values())
        bm25 = rag.BM25Retriever.from_documents(all_chunks)
        bm25.k = 3
        dense = d.as_retriever(search_kwargs={"k": 3})
        return rag.EnsembleRetriever(retrievers=[dense, bm25], weights=[0.6, 0.4])

    # Full Reranked Advanced Retriever
    reranked_fn = lambda d: rag.get_retriever(d, mode="advanced")
    
    # Run evaluations
    basic_results = evaluate_configuration(db, "1. Basic FAISS (k=4)", basic_fn)
    ensemble_results = evaluate_configuration(db, "2. Hybrid Ensemble (FAISS k=3 + BM25 k=3)", advanced_ensemble_k_fn)
    reranked_results = evaluate_configuration(db, "3. Advanced Reranked (Ensemble + Cross-Encoder top_n=3)", reranked_fn)
    
    # Print results summary table
    print("\n" + "="*80)
    print("                        RETRIEVAL EVALUATION RESULTS SUMMARY")
    print("="*80)
    print(f"{'Configuration':<50} | {'Latency':<10} | {'In-Domain':<10} | {'OOD Accuracy':<12} | {'Overall':<8}")
    print(f"{'':<50} | {'(ms)':<10} | {'Recall@K':<10} | {'(Bypass)':<12} | {'Recall':<8}")
    print("-"*80)
    for res in [basic_results, ensemble_results, reranked_results]:
        print(f"{res['name']:<50} | "
              f"{res['avg_latency_ms']:>8.1f}ms | "
              f"{res['in_domain_accuracy']:>8.1f}% | "
              f"{res['ood_accuracy']:>10.1f}% | "
              f"{res['overall_accuracy']:>6.1f}%")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
