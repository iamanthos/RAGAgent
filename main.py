from graphs.rag_graph import (
    graph
)
from utils.memory_store import (
    save_memory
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

    save_memory(
        query,
        answer
    )   

    history += f"""
User: {query}
Assistant: {answer}
"""