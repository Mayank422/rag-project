"""
ollama_llm.py
-------------
Lightweight Ollama wrapper (TinyLlama)
Uses subprocess instead of heavy SDK
"""

import subprocess


class OllamaLLM:
    def __init__(self, model_name: str = "tinyllama"):
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        """
        Send prompt to Ollama model and return response
        """

        try:
            result = subprocess.run(
                ["ollama", "run", self.model_name],
                input=prompt,
                text=True,
                capture_output=True,
                encoding="utf-8",
                errors="ignore"   # 🔥 Unicode crash fix
            )

            if result.returncode != 0:
                return f"Ollama Error: {result.stderr}"

            return result.stdout.strip()

        except Exception as e:
            return f"Ollama Exception: {str(e)}"
