import json
import os

MEMORY_FILE = os.path.join(
    "memory",
    "conversation.json"
)


def load_memory():

    if not os.path.exists(
        MEMORY_FILE
    ):
        return []

    with open(
        MEMORY_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def save_memory(
    question,
    answer
):

    memory = load_memory()

    memory.append(
        {
            "question":
            question,

            "answer":
            answer
        }
    )

    with open(
        MEMORY_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            memory,
            f,
            indent=4
        )