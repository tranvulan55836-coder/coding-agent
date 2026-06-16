from memory.conversation_memory import (
    ConversationMemory
)


def test_memory():

    memory = (
        ConversationMemory()
    )

    memory.add_user_message(
        "hello"
    )

    memory.add_assistant_message(
        "world"
    )

    assert (
        len(
            memory.history()
        ) == 2
    )