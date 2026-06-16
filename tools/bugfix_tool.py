from llm.model_factory import ModelFactory
from llm.prompts import BUG_PROMPT

from tools.base_tool import BaseTool


class BugFixTool(BaseTool):

    name = "bug"

    def __init__(self):

        self.llm = ModelFactory.get_llm()

    def run(
        self,
        code: str
    ) -> str:

        prompt = BUG_PROMPT.format(
            code=code
        )

        response = self.llm.invoke(
            prompt
        )

        return response.content