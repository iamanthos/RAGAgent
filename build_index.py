import os

from utils.chunker import (
    chunk_text
)

from utils.vector_store import (
    save_chunks
)

DOCUMENT_DIR = "documents"

all_chunks = []

for filename in os.listdir(
    DOCUMENT_DIR
):

    path = os.path.join(
        DOCUMENT_DIR,
        filename
    )

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as f:

        text = f.read()

    chunks = chunk_text(
        text
    )

    for chunk in chunks:

        all_chunks.append(
            {
                "document": filename,
                "text": chunk
            }
        )

print(
    "\n===== DOCUMENTS INDEXED ====="
)

for chunk in all_chunks:

    print(
        f"{chunk['document']} -> {chunk['text'][:50]}"
    )

save_chunks(
    all_chunks
)

print(
    "\nIndex Created Successfully"
)