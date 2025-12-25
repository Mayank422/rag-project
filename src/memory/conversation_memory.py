"""
conversation_memory.py
----------------------
Simple conversation memory
"""

class ConversationMemory:
    def __init__(self):
        self.history = []

    def add(self, query: str, answer: str):
        self.history.append({
            "query": query,
            "answer": answer
        })

    def get_history(self):
        return self.history

    def summarize(self):
        """
        Memory ko prompt me add karne ke liye
        """
        summary = ""
        for i, item in enumerate(self.history[-3:], 1):
            summary += f"Q{i}: {item['query']}\nA{i}: {item['answer']}\n"
        return summary.strip()
