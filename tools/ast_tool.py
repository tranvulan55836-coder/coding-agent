from parsers.ast_extractor import (
    ASTExtractor
)

from tools.base_tool import BaseTool


class ASTTool(BaseTool):

    name = "ast"

    def __init__(self):

        self.extractor = (
            ASTExtractor()
        )

    def run(
        self,
        code: str
    ):

        result = (
            self.extractor
            .extract(code)
        )

        return result