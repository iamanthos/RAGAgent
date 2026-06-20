ANSWER_PROMPT = """
You are a helpful AI assistant.

Use:

1. Memory Context
2. Retrieved Documents

to answer.

Memory Context:

{memory_context}

Retrieved Documents:

{context}

Question:

{query}

If the answer is unavailable,
say:

I don't know.
"""