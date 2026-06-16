from typing import TypedDict


class AgentState(TypedDict):

    query: str

    code: str

    tool: str

    context: str

    answer: str