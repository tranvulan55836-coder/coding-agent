from agent.coding_agent import (
    CodingAgent
)

agent = CodingAgent()

code = """
def login(
    username,
    password
):
    pass
"""

result = agent.chat(
    "Explain code",
    code
)

print(result)
