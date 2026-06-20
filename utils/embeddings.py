from sentence_transformers import (
    SentenceTransformer
)

print(
    "Loading embedding model..."
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    local_files_only=True
)


def create_embedding(text):

    embedding = model.encode(
        text
    )

    return embedding.tolist()