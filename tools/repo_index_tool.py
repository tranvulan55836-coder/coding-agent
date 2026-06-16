from tools.base_tool import BaseTool

from indexing.repo_indexer import (
    RepoIndexer
)


class RepoIndexTool(BaseTool):

    name = "repo_index"

    def __init__(self):

        self.indexer = RepoIndexer()

    def run(
        self,
        repo_path: str
    ):

        return (
            self.indexer.build(
                repo_path
            )
        )