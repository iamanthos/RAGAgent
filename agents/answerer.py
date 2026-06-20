from config import llm

from prompts.answer_prompt import (
    ANSWER_PROMPT
)


def answerer_node(state):

    prompt = ANSWER_PROMPT.format(

        memory_context=
        state.get(
            "memory_context",
            ""
        ),

        context=
        state[
            "retrieved_context"
        ],

        query=
        state[
            "query"
        ]
    )

    response = llm.invoke(
        prompt
    )

    source_text = "\n".join(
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

{source_text}
"""

    return {
        "answer":
        final_answer
    }