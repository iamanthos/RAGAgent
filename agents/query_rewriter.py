from config import llm

from utils.json_parser import (
    parse_json
)


def query_rewriter_node(state):

    prompt = f"""
You are a query rewriting agent.

Using the conversation history,
rewrite the current question into
a fully standalone search query.

Conversation:

{state.get("history", "")}

Current Question:

{state["query"]}

Return JSON only:

{{
    "query":"rewritten query"
}}
"""

    response = llm.invoke(
        prompt
    )

    print(
        "\n===== REWRITER RAW ====="
    )

    print(
        repr(
            response.content
        )
    )

    data = parse_json(
        response.content
    )

    rewritten_query = data.get(
        "query",
        state["query"]
    )

    print(
        "\n===== REWRITTEN QUERY ====="
    )

    print(
        rewritten_query
    )

    return {
        "rewritten_query":
        rewritten_query
    }