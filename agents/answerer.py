from config import llm

from prompts.answer_prompt import (
    ANSWER_PROMPT
)


def answerer_node(state):

    prompt = ANSWER_PROMPT.format(
        history=state.get(
            "history",
            ""
        ),
        context=state[
            "retrieved_context"
        ],
        query=state["query"]
    )

    response = llm.invoke(
        prompt
    )

    sources = "\n".join(
        [
            f"- {source}"
            for source in state.get(
                "sources",
                []
            )
        ]
    )

    final_answer = f"""
{response.content}

Sources:

{sources}
"""

    return {
        "answer": final_answer
    }