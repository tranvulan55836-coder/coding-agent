from agent.coding_agent import (
    CodingAgent
)


def test_agent():

    agent = (
        CodingAgent()
    )

    result = agent.chat(
        "explain",
        """
        def add(a,b):
            return a+b
        """
    )

    assert result