from tools.base_tool import BaseTool

from vectordb.retriever import (
    VectorRetriever
)


class CodeSearchTool(BaseTool):

    name = "search"

    def __init__(self):

        self.retriever = (
            VectorRetriever()
        )

    def run(
        self,
        query: str
    ):

        results = (
            self.retriever.search(
                query
            )
        )

        return results