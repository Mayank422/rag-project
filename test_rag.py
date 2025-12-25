"""
STEP-7 FINAL TEST: Full RAG System
"""

from src.rag.rag_pipeline import RAGPipeline

rag = RAGPipeline()

print("\n=== RAG SYSTEM READY ===\n")

while True:
    query = input("Ask a question (or 'exit'): ")

    if query.lower() == "exit":
        break

    answer = rag.ask(query)
    print("\nAnswer:\n")
    print(answer)
    print("\n" + "=" * 50 + "\n")
