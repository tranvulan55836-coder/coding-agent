class PromptBuilder:

    def build(
        self,
        query,
        documents
    ):

        context = ""

        for doc in documents:

            context += f"""
FILE:
{doc.file_path}

CONTENT:
{doc.content}

====================
"""

        prompt = f"""
You are a senior software engineer.

Answer user question
based on repository context.

Question:

{query}

Repository Context:

{context}

Answer:
"""

        return prompt