from tools.base_tool import (
    BaseTool
)


class MemoryTool(BaseTool):

    name = "memory"

    def __init__(self):

        self.memory = []

    def run(
        self,
        query
    ):

        return self.memory