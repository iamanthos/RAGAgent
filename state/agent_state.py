from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    retrieved_context: str

    answer: str