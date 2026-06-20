from utils.vector_store import (
    search_chunks
)


def retriever_node(state):

    results = search_chunks(
        state["query"]
    )

    context_parts = []

    print(
        "\n===== RETRIEVED CHUNKS ====="
    )

    for item in results:

        print(
            f"\nSOURCE: {item['document']}"
        )

        print(
            item["text"]
        )

        context_parts.append(
            f"""
Source:
{item['document']}

Content:
{item['text']}
"""
        )

    return {

        "retrieved_context":
        "\n\n".join(
            context_parts
        )
    }