from llm.model_factory import (
    ModelFactory
)


class MemorySummarizer:

    def __init__(self):

        self.llm = (
            ModelFactory.get_llm()
        )

    def summarize(
        self,
        messages
    ):

        text = "\n".join(
            [
                f"{m.role}: {m.content}"
                for m in messages
            ]
        )

        prompt = f"""
Summarize conversation.

{text}
"""

        result = (
            self.llm.invoke(
                prompt
            )
        )

        return result.content