from langchain_community.document_loaders import TextLoader


def load_text(file_path):
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()


    for doc in documents:
        doc.metadata["source"] = file_path
        doc.metadata["file_path"] = "text"

        return documents