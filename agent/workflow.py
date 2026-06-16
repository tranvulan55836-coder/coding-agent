from agent.router import (
    Router
)

from agent.tool_executor import (
    ToolExecutor
)

from agent.reflection import (
    Reflection
)


class AgentWorkflow:

    def __init__(self):

        self.router = Router()

        self.executor = (
            ToolExecutor()
        )

        self.reflection = (
            Reflection()
        )

    def run(
        self,
        query,
        payload
    ):

        tool = (
            self.router.route(
                query
            )
        )

        result = (
            self.executor.execute(
                tool,
                payload
            )
        )

        reviewed = (
            self.reflection.review(
                query,
                str(result)
            )
        )

        return reviewed