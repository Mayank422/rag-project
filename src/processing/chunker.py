"""
chunker.py
----------
Recursive chunking implementation.


Har chunk ke saath metadata preserve hota hai
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def recursive_chunk_documents(
    documents,
    chunk_size=500,
    chunk_overlap=100
):
    """
    documents      : List[Document]
    chunk_size     : max characters per chunk
    chunk_overlap  : overlap between chunks

    return         : List[Document] (chunked)
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=[
            "\n\n",  # paragraphs
            "\n",    # lines
            ". ",    # sentences
            " ",     # words
            ""
        ]
    )

    chunked_docs = []

    for doc_index, doc in enumerate(documents):
        chunks = splitter.split_text(doc.page_content)

        for chunk_index, chunk_text in enumerate(chunks):
            chunk_metadata = doc.metadata.copy()

            # Extra chunk-level metadata
            chunk_metadata["chunk_index"] = chunk_index
            chunk_metadata["parent_doc_index"] = doc_index
            chunk_metadata["chunk_size"] = len(chunk_text)

            chunked_docs.append(
                Document(
                    page_content=chunk_text,
                    metadata=chunk_metadata
                )
            )

    return chunked_docs
