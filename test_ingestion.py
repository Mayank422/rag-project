"""
STEP-2 FINAL VERIFICATION: File Ingestion
---------------------------------------
Is script se hum verify karte hain:
- File load ho rahi hai ya nahi
- Document object ban raha hai ya nahi
"""

import os
from src.ingestion.file_router import load_file

UPLOAD_DIR = "data/uploads"

all_documents = []

print("\n=== STEP-2 INGESTION FINAL TEST ===")

for filename in os.listdir(UPLOAD_DIR):
    file_path = os.path.join(UPLOAD_DIR, filename)

    print(f"\nLoading file: {filename}")

    docs = load_file(file_path)

    print(f"Documents created: {len(docs)}")

    if docs:
        print("Sample metadata:", docs[0].metadata)
        print("Sample content (first 150 chars):")
        print(docs[0].page_content[:150])

    all_documents.extend(docs)

print("\n----------------------------------")
print(f"TOTAL DOCUMENTS LOADED: {len(all_documents)}")
print("----------------------------------")
print("STEP-2 FINAL VERIFICATION COMPLETE\n")
