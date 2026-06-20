from config import llm

from prompts.answer_prompt import (
    ANSWER_PROMPT
)


def answerer_node(state):

    prompt = ANSWER_PROMPT.format(
        context=state["retrieved_context"],
        query=state["query"]
    )

    response = llm.invoke(
        prompt
    )

    print(
        "\n===== RAW ANSWER ====="
    )

    print(
        repr(
            response.content
        )
    )

    return {
        "answer": response.content
    }