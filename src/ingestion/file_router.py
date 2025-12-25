"""
File Router
-----------
- File extension ke basis pe
- correct loader call karta hai
"""
import os
from src.ingestion.pdf_loader import load_pdf
from src.ingestion.word_loader import load_word
from src.ingestion.excel_loader import load_excel
from src.ingestion.text_loader import load_text



def load_file(file_path):
    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return load_pdf(file_path)
    
    elif extension in [".docx", ".doc"]:
        return load_word(file_path)
    
    elif extension in [".xlsx", ".xls",".csv"]:
        return load_excel(file_path)
    
    elif extension in [".txt"]:
        return load_text(file_path)
    
    else:
        ValueError(f"unsupported file type :{extension}")

