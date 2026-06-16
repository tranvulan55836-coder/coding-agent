from memory.short_term import (
    ShortTermMemory
)

from memory.long_term import (
    LongTermMemory
)

from memory.summarizer import (
    MemorySummarizer
)


class ConversationMemory:

    def __init__(self):

        self.short_term = (
            ShortTermMemory()
        )

        self.long_term = (
            LongTermMemory()
        )

        self.summarizer = (
            MemorySummarizer()
        )

    def add_user_message(
        self,
        message
    ):

        self.short_term.add(
            "user",
            message
        )

    def add_assistant_message(
        self,
        message
    ):

        self.short_term.add(
            "assistant",
            message
        )

    def history(self):

        return (
            self.short_term.get_all()
        )

    def summary(self):

        return (
            self.summarizer
            .summarize(
                self.history()
            )
        )