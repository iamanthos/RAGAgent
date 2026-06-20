ANSWER_PROMPT = """
You are a helpful AI assistant.

Use ONLY the retrieved context
to answer the question.

If the answer is not present
in the context, say:

I don't know based on the document.

Context:

{context}

Question:

{query}
"""