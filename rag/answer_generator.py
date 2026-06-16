from llm.model_factory import (
    ModelFactory
)


class AnswerGenerator:

    def __init__(self):

        self.llm = (
            ModelFactory.get_llm()
        )

    def generate(
        self,
        prompt
    ):

        response = (
            self.llm.invoke(
                prompt
            )
        )

        return response.content