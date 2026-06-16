from memory.memory_store import (
    MemoryStore
)


class LongTermMemory:

    def __init__(self):

        self.store = (
            MemoryStore()
        )

    def save_fact(
        self,
        key,
        value
    ):

        self.store.set(
            key,
            value
        )

    def recall(
        self,
        key
    ):

        return self.store.get(
            key
        )