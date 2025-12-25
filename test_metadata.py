import os
from src.ingestion.file_router import load_file
from src.processing.metadata_extractor import enrich_metadata

UPLOAD_DIR = "data/uploads"

print("\n=== STEP_3 Metadata Test ===")

for filename in os.listdir(UPLOAD_DIR):
    file_path = os.path.join(UPLOAD_DIR, filename)

    docs = load_file(file_path)
    if not docs:
        continue

    doc = enrich_metadata(docs[0])

    print("\nFile:", filename)
    print("Metadata:", doc.metadata)
    print("Content preview:", doc.page_content[:120])

    print("\n=== STEP-3 TEST COMPLETE ===")