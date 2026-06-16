from llm.model_factory import (
    ModelFactory
)


class Reflection:

    def __init__(self):

        self.llm = (
            ModelFactory.get_llm()
        )

    def review(
        self,
        question,
        answer
    ):

        prompt = f"""
Review answer.

Question:
{question}

Answer:
{answer}

Check:

1 Correctness

2 Missing Information

3 Improvement

Return improved answer.
"""

        result = (
            self.llm.invoke(
                prompt
            )
        )

        return result.content