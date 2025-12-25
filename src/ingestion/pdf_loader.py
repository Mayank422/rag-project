from langchain_community.document_loaders import PyPDFLoader



def load_pdf(file_path):
    """
    Input  : PDF file ka path
    Output : List[Document]
    """
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    # attached basic meta data

    for doc in documents:
        doc.metadata["source"] = file_path
        doc.metadata[file_path] = "pdf"

        return documents