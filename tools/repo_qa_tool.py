from tools.base_tool import (
    BaseTool
)

from rag.repo_qa import (
    RepoQA
)


class RepoQATool(BaseTool):

    name = "repo_qa"

    def __init__(self):

        self.qa = RepoQA()

    def run(
        self,
        query: str
    ):

        return self.qa.ask(
            query
        )