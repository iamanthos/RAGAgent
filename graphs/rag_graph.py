from langgraph.graph import (
    StateGraph,
    END
)

from state.agent_state import (
    AgentState
)

from agents.retriever import (
    retriever_node
)

from agents.answerer import (
    answerer_node
)


builder = StateGraph(
    AgentState
)

builder.add_node(
    "retriever",
    retriever_node
)

builder.add_node(
    "answerer",
    answerer_node
)

builder.set_entry_point(
    "retriever"
)

builder.add_edge(
    "retriever",
    "answerer"
)

builder.add_edge(
    "answerer",
    END
)

graph = builder.compile()