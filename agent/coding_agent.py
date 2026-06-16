from agent.workflow import (
    AgentWorkflow
)

from agent.memory_manager import (
    AgentMemoryManager
)


class CodingAgent:

    def __init__(self):
        self.workflow = (
            AgentWorkflow()
        )

        self.memory = (
            AgentMemoryManager()
        )

    def chat(
            self,
            query,
            payload
    ):
        answer = (
            self.workflow.run(
                query,
                payload
            )
        )

        self.memory.save_turn(
            query,
            answer
        )

        return answer
