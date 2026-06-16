from collections import deque

from memory.models import (
    MemoryItem
)


class ShortTermMemory:

    def __init__(
        self,
        max_messages=20
    ):

        self.messages = deque(
            maxlen=max_messages
        )

    def add(
        self,
        role,
        content
    ):

        from datetime import datetime

        self.messages.append(
            MemoryItem(
                role=role,
                content=content,
                timestamp=datetime.now()
            )
        )

    def get_all(self):

        return list(
            self.messages
        )

    def clear(self):

        self.messages.clear()