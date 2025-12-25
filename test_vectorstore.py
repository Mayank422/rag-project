"""
STEP-5 TEST: FAISS Vector Store
-------------------------------
End-to-end test till vector storage
"""

import os
from src.ingestion.file_router import load_file
from src.processing.metadata_extractor import enrich_metadata
from src.processing.chunker import recursive_chunk_documents
from src.vectorstore.faiss_store import FAISSVectorStore

UPLOAD_DIR = "data/uploads"

print("\n=== STEP-5 VECTOR STORE TEST ===")

# 1️⃣ Ingestion + metadata
docs = []
for filename in os.listdir(UPLOAD_DIR):
    file_path = os.path.join(UPLOAD_DIR, filename)
    for doc in load_file(file_path):
        docs.append(enrich_metadata(doc))

# 2️⃣ Chunking
chunks = recursive_chunk_documents(docs)

print(f"Documents after chunking: {len(chunks)}")

# 3️⃣ FAISS store
vectorstore = FAISSVectorStore()
vectorstore.build_index(chunks)
vectorstore.save()

print("FAISS index created & saved successfully")

print("=== STEP-5 TEST COMPLETE ===")
