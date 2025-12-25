"""
Excel / CSV Loader
------------------
- Row-wise data read karta hai
- Har row ko ek Document banata hai
"""

import pandas as pd
from langchain_core.documents import Document




def load_excel(file_path):
    """
    Input  : Excel / CSV file path
    Output : List[Document]
    """
    documents = []

    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path)

    # Har row ko text me convert kar rahe hain
    for index, row in df.iterrows():
        content = row.to_string()

        doc = Document(
            page_content=content,
            metadata={
                "source": file_path,
                "file_type": "excel",
                "row": index
            }
        )
        documents.append(doc)

    return documents
