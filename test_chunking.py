"""
STEP-4 TEST: Recursive Chunking
-------------------------------
Ingestion + Metadata + Chunking
"""

import os
from src.ingestion.file_router import load_file
from src.processing.metadata_extractor import enrich_metadata
from src.processing.chunker import recursive_chunk_documents

UPLOAD_DIR = "data/uploads"

print("\n=== STEP-4 CHUNKING TEST ===")

all_docs = []

for filename in os.listdir(UPLOAD_DIR):
    file_path = os.path.join(UPLOAD_DIR, filename)

    docs = load_file(file_path)

    for doc in docs:
        enriched_doc = enrich_metadata(doc)
        all_docs.append(enriched_doc)

chunked_docs = recursive_chunk_documents(all_docs)

print(f"\nTotal original documents : {len(all_docs)}")
print(f"Total chunks created     : {len(chunked_docs)}\n")

# Show sample chunks
for i, chunk in enumerate(chunked_docs[:3]):
    print(f"--- Chunk {i+1} ---")
    print("Metadata:", chunk.metadata)
    print("Content:", chunk.page_content[:120])
    print()

print("=== STEP-4 TEST COMPLETE ===")
