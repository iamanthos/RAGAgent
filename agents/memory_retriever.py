from utils.memory_store import (
    load_memory
)


def memory_retriever_node(state):

    memories = load_memory()

    query = state[
        "rewritten_query"
    ].lower()

    matched = []

    for item in memories:

        text = (
            item["question"]
            + " "
            + item["answer"]
        ).lower()

        if any(
            word in text
            for word in query.split()
        ):
            matched.append(
                item
            )

    memory_context = ""

    for item in matched[-5:]:

        memory_context += f"""
User:
{item['question']}

Assistant:
{item['answer']}
"""

    print(
        "\n===== MEMORY CONTEXT ====="
    )

    print(
        memory_context
    )

    return {
        "memory_context":
        memory_context
    }