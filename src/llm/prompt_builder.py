def build_prompt(query: str, documents: list) -> str:
    if not documents:
        return (
            "No relevant documents were found.\n\n"
            "STRICT RULE:\n"
            "- If the answer is not present in the documents, reply exactly:\n"
            "'This information is not available in the provided documents.'"
        )

    context_blocks = []
    years = set()

    for doc in documents:
        year = doc.metadata.get("year", "UNKNOWN")
        years.add(year)

        context_blocks.append(
            f"[YEAR: {year}]\n{doc.page_content.strip()}"
        )

    context_text = "\n\n---\n\n".join(context_blocks)

    return f"""
You are a STRICT company policy analysis assistant.

RULES (MANDATORY):
1. Use ONLY the information in the CONTEXT.
2. DO NOT guess or add external knowledge.
3. DO NOT mix different years.
4. Answer ONLY for the year asked in the question.
5. If the requested year is NOT present in CONTEXT, say EXACTLY:
   "This information is not available in the provided documents."
6. NEVER explain rules in the answer.
7. NEVER mention future or past years unless explicitly asked.

CONTEXT:
{context_text}

QUESTION:
{query}

FINAL ANSWER:
"""
