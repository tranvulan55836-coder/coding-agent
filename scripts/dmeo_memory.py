from agent.coding_agent import (
    CodingAgent
)

agent = CodingAgent()

agent.chat(
    "Explain login()",
    """
    def login():
        pass
    """
)

agent.chat(
    "What bug exists?",
    ""
)

history = (
    agent.memory
    .get_history()
)

for item in history:

    print(
        item.role,
        item.content[:80]
    )