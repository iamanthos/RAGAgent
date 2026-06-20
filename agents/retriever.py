from utils.vector_store import (
    search_chunks
)


def retriever_node(state):

    results = search_chunks(
        state["query"]
    )

    context = "\n\n".join(
        results
    )

    print(
        "\n===== RETRIEVED CHUNKS ====="
    )

    print(context)

    return {
        "retrieved_context": context
    }