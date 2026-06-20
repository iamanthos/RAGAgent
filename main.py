from graphs.rag_graph import (
    graph
)

query = input(
    "Enter your question: "
)

result = graph.invoke(
    {
        "query": query
    }
)

print(
    "\n===== ANSWER ====="
)

print(
    result["answer"]
)