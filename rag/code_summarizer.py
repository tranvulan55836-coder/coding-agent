from llm.model_factory import (
    ModelFactory
)


class CodeSummarizer:

    def __init__(self):

        self.llm = (
            ModelFactory.get_llm()
        )

    def summarize(
        self,
        code
    ):

        prompt = f"""
Summarize code.

Code:

{code}
"""

        result = (
            self.llm.invoke(
                prompt
            )
        )

        return result.content