from utils.chunker import (
    chunk_text
)

from utils.vector_store import (
    save_chunks
)


with open(
    "documents/knowledge.txt",
    "r",
    encoding="utf-8"
) as f:

    text = f.read()

chunks = chunk_text(
    text
)

print(
    "\n===== CHUNKS ====="
)

for i, chunk in enumerate(
    chunks,
    start=1
):

    print(
        f"\nChunk {i}"
    )

    print(chunk)

save_chunks(
    chunks
)

print(
    "\nIndex Created Successfully"
)