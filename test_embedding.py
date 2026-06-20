from utils.embeddings import (
    create_embedding
)

vector = create_embedding(
    "What is LangGraph?"
)

print(
    len(vector)
)

print(
    vector[:5]
)