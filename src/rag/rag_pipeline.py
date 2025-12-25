import re
from src.vectorstore.faiss_store import FAISSVectorStore
from src.retrieval.retriever import MetadataAwareRetriever
from src.llm.ollama_llm import OllamaLLM
from src.llm.prompt_builder import build_prompt
from src.memory.conversation_memory import ConversationMemory


class RAGPipeline:
    def __init__(self):
        self.vectorstore = FAISSVectorStore()
        self.vectorstore.save()
        print("verified")

        self.retriever = MetadataAwareRetriever(self.vectorstore)
        self.llm = OllamaLLM(model="tinyllama")
        self.memory = ConversationMemory()

    def _extract_year(self, query: str):
        match = re.search(r"(19|20)\d{2}", query)
        return int(match.group()) if match else None

    def ask(self, query: str):
        query_year = self._extract_year(query)

        docs = self.retriever.retrieve(
            query=query,
            top_k=3,
            min_year=query_year,
            company_only=True
        )

        prompt = build_prompt(query, docs)

        answer = self.llm.generate(prompt)

        # ❗ Save memory ONLY if answer is valid
        if "not available" not in answer.lower():
            self.memory.add(query, answer)

        return answer
