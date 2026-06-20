from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    rewritten_query: str

    history: str

    memory_context: str

    retrieved_context: str

    sources: list

    answer: str