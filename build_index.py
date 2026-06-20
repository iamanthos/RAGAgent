import os

from utils.chunker import (
    chunk_text
)

from utils.vector_store import (
    save_chunks
)

from utils.pdf_loader import (
    load_pdf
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

    if filename.endswith(
        ".pdf"
    ):

        pages = load_pdf(
            path
        )

        for page in pages:

            chunks = chunk_text(
                page["text"]
            )

            for chunk in chunks:

                all_chunks.append(
                    {
                        "document":
                        filename,

                        "page":
                        page["page"],

                        "text":
                        chunk
                    }
                )

    elif filename.endswith(
        ".txt"
    ):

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
                    "document":
                    filename,

                    "page":
                    0,

                    "text":
                    chunk
                }
            )

print(
    "\n===== DOCUMENTS INDEXED ====="
)

for chunk in all_chunks:

    print(
        f"{chunk['document']} "
        f"(Page {chunk['page']})"
    )

save_chunks(
    all_chunks
)

print(
    "\nIndex Created Successfully"
)