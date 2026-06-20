import json
import os

from utils.embeddings import (
    create_embedding
)

from utils.similarity import (
    cosine_similarity
)


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

VECTOR_FILE = os.path.join(
    BASE_DIR,
    "memory",
    "vector_store.json"
)


def save_chunks(chunks):

    data = []

    for chunk in chunks:

        data.append(
            {
                "text": chunk,
                "embedding": create_embedding(
                    chunk
                )
            }
        )

    with open(
        VECTOR_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f
        )


def load_vectors():

    if not os.path.exists(
        VECTOR_FILE
    ):
        return []

    with open(
        VECTOR_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def search_chunks(
    query,
    top_k=3
):

    vectors = load_vectors()

    query_embedding = create_embedding(
        query
    )

    scored = []

    for item in vectors:

        score = cosine_similarity(
            query_embedding,
            item["embedding"]
        )

        scored.append(
            (
                score,
                item["text"]
            )
        )

    scored.sort(
        reverse=True,
        key=lambda x: x[0]
    )

    return [
        text
        for _, text in scored[:top_k]
    ]