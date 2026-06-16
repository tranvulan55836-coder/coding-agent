from memory.conversation_memory import (
    ConversationMemory
)


class AgentMemoryManager:

    def __init__(self):
        self.memory = (
            ConversationMemory()
        )

    def save_turn(
            self,
            query,
            answer
    ):
        self.memory.add_user_message(
            query
        )

        self.memory.add_assistant_message(
            answer
        )

    def get_history(self):
        return (
            self.memory.history()
        )

    def get_summary(self):
        return (
            self.memory.summary()
        )
