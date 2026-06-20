from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    rewritten_query: str

    history: str

    retrieved_context: str

    sources: list

    answer: str