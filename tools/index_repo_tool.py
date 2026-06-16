from tools.base_tool import BaseTool

from indexing.vector_indexer import (
    VectorIndexer
)


class IndexRepoTool(BaseTool):

    name = "index_repo"

    def __init__(self):

        self.indexer = (
            VectorIndexer()
        )

    def run(
        self,
        repo_path: str
    ):

        self.indexer.build(
            repo_path
        )

        return {
            "status": "success"
        }