"""
retriever.py
------------
Metadata-aware FAISS retriever

Features:
- Query embedding
- FAISS similarity search
- Year-based filtering (e.g. >= 2022)
- Company-only filtering
- Duplicate chunk removal (IMPORTANT)
"""

from sentence_transformers import SentenceTransformer


class MetadataAwareRetriever:
    def __init__(
        self,
        vectorstore,
        embedding_model_name: str = "all-MiniLM-L6-v2"
    ):
        self.vectorstore = vectorstore
        self.model = SentenceTransformer(
            embedding_model_name,
            local_files_only=True
        )


    def embed_query(self, query: str):
        """
        User query -> embedding
        """
        return self.model.encode(query, convert_to_numpy=True)

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        min_year: int | None = None,
        company_only: bool = False
    ):
        """
        query        : user question
        top_k        : final number of chunks to return
        min_year     : year filter (>= min_year)
        company_only : sirf company related documents

        return       : List[Document]
        """

        # 1️⃣ Query embedding
        query_embedding = self.embed_query(query)

        # 2️⃣ FAISS similarity search
        # top_k * 3 -> filtering ke baad bhi enough docs milen
        candidates = self.vectorstore.search(
            query_embedding,
            top_k=top_k * 3
        )

        filtered_docs = []
        seen_chunks = set()  # deduplication ke liye

        # 3️⃣ Metadata filtering + deduplication
        for doc in candidates:
            metadata = doc.metadata

            year = metadata.get("year")
            is_company = metadata.get("is_company_data")

            # 🔹 Dedup key (source + chunk index)
            chunk_id = (
                metadata.get("source"),
                metadata.get("chunk_index")
            )

            # Duplicate chunk skip
            if chunk_id in seen_chunks:
                continue

            # Year filter
            if min_year is not None:
                if year is None or year < min_year:
                    continue

            # Company-only filter
            if company_only and not is_company:
                continue

            # Passed all filters
            filtered_docs.append(doc)
            seen_chunks.add(chunk_id)

            if len(filtered_docs) >= top_k:
                break

        return filtered_docs
