from graphs.rag_graph import (
    graph
)

history = ""

while True:

    query = input(
        "\nEnter your question: "
    )

    if query.lower() == "exit":

        break

    result = graph.invoke(
        {
            "query": query,
            "history": history
        }
    )

    answer = result["answer"]

    print(
        "\n===== ANSWER ====="
    )

    print(
        answer
    )

    history += f"""
User: {query}
Assistant: {answer}
"""