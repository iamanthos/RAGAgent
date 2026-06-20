from langgraph.graph import (
    StateGraph,
    END
)

from state.agent_state import (
    AgentState
)

from agents.query_rewriter import (
    query_rewriter_node
)

from agents.memory_retriever import (
    memory_retriever_node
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
    "query_rewriter",
    query_rewriter_node
)

builder.add_node(
    "memory_retriever",
    memory_retriever_node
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
    "query_rewriter"
)

builder.add_edge(
    "query_rewriter",
    "memory_retriever"
)

builder.add_edge(
    "memory_retriever",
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