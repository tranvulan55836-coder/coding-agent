from llm.model_factory import ModelFactory
from llm.prompts import EXPLAIN_PROMPT

from tools.base_tool import BaseTool


class ExplainTool(BaseTool):

    name = "explain"

    def __init__(self):

        self.llm = ModelFactory.get_llm()

    def run(
        self,
        code: str
    ) -> str:

        prompt = EXPLAIN_PROMPT.format(
            code=code
        )

        response = self.llm.invoke(
            prompt
        )

        return response.content