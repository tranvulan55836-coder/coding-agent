from typing import TypedDict


class GraphState(
    TypedDict
):

    query: str

    tool: str

    payload: str

    result: str

    answer: str