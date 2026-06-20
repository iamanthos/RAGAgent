from utils.vector_store import (
    search_chunks
)


def retriever_node(state):

    retrieval_query = f"""
Conversation:

{state.get("history", "")}

Current Question:

{state["query"]}
"""

    print(
        "\n===== RETRIEVAL QUERY ====="
    )

    print(
        retrieval_query
    )

    results = search_chunks(
        retrieval_query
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

    sources = list(
        {
            item["document"]
            for item in results
        }
    )

    print(
        "\n===== SOURCES ====="
    )

    print(
        sources
    )

    return {

        "retrieved_context":
        "\n\n".join(
            context_parts
        ),

        "sources":
        sources
    }