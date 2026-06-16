from llm.model_factory import ModelFactory
from llm.prompts import TEST_PROMPT

from tools.base_tool import BaseTool


class TestTool(BaseTool):

    name = "test"

    def __init__(self):

        self.llm = ModelFactory.get_llm()

    def run(
        self,
        code: str
    ) -> str:

        prompt = TEST_PROMPT.format(
            code=code
        )

        response = self.llm.invoke(
            prompt
        )

        return response.content