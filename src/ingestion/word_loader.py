"""
Word Loader
-----------
.docx / .doc files ko read karta hai
aur LangChain Document return karta hai
"""

from langchain_community.document_loaders import Docx2txtLoader


def load_word(file_path):
    """
    Input  : Word file ka path
    Output : List[Document]
    """
    loader = Docx2txtLoader(file_path)
    documents = loader.load()

    for doc in documents:
        doc.metadata["source"] = file_path
        doc.metadata["file_type"] = "word"

    return documents
