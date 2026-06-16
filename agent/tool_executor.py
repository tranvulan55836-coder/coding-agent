from tools.tool_registry import (
    ToolRegistry
)


class ToolExecutor:

    def __init__(self):

        self.registry = (
            ToolRegistry()
        )

    def execute(
        self,
        tool_name,
        payload
    ):

        tool = (
            self.registry
            .get_tool(tool_name)
        )

        if not tool:

            raise ValueError(
                f"Tool {tool_name} not found"
            )

        return tool.run(
            payload
        )