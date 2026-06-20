from rank_bm25 import BM25Okapi

from utils.vector_store import (
    load_vectors
)


def keyword_search(
    query,
    top_k=3
):

    vectors = load_vectors()

    corpus = [
        item["text"].split()
        for item in vectors
    ]

    bm25 = BM25Okapi(
        corpus
    )

    scores = bm25.get_scores(
        query.split()
    )

    ranked = sorted(
        zip(
            scores,
            vectors
        ),
        reverse=True,
        key=lambda x: x[0]
    )

    return [
        item
        for _, item in ranked[:top_k]
    ]