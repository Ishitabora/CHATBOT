from ollama import chat


def generate_answer(query, retrieved_chunks):
    """
    Generate an answer using the retrieved chunks as context.
    """

    # Combine retrieved chunks into one context
    context = "\n\n".join(
        chunk["content"] for chunk in retrieved_chunks
    )

    # Prompt for the LLM
    prompt = f"""
You are a helpful AI assistant for a Retrieval-Augmented Generation (RAG) system.

Answer the user's question ONLY using the information provided in the context.

Rules:
1. Keep the answer concise (maximum 2-3 sentences or 50 words).
2. Write the answer in your own words.
3. Do NOT copy sentences directly from the context.
4. Do NOT use outside knowledge.
5. Do NOT mention the context or say phrases like "According to the context".
6. If the answer is not present in the context, reply exactly:
"I couldn't find that information in the documents."

Context:
{context}

Question:
{query}

Answer:
"""

    # Send prompt to Ollama
    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]