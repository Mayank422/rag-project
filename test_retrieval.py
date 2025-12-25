"""
STEP-6 TEST: Metadata-Aware Retrieval
------------------------------------
Query + FAISS + Year filter
"""

from src.vectorstore.faiss_store import FAISSVectorStore
from src.retrieval.retriever import MetadataAwareRetriever

print("\n=== STEP-6 RETRIEVAL TEST ===")

# Load vectorstore
vectorstore = FAISSVectorStore()
vectorstore.load()

retriever = MetadataAwareRetriever(vectorstore)

query = "What is the company policy for employees?"

results = retriever.retrieve(
    query=query,
    top_k=3,
    min_year=2022,
    company_only=True
)

print(f"\nQuery: {query}")
print(f"Results found: {len(results)}\n")

for i, doc in enumerate(results, 1):
    print(f"--- Result {i} ---")
    print("Metadata:", doc.metadata)
    print("Content:", doc.page_content[:150])
    print()

print("=== STEP-6 TEST COMPLETE ===")
