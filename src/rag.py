from retrieval import retrieve

def build_context(results):
    return "\n\n".join(r["chunk"] for r in results)


def rag_prompt(context, question):
    return f"""
You are a helpful assistant.
Answer ONLY using the context below.
If the answer is not present, say "I don't know."

Context:
{context}

Question:
{question}

Answer:
"""


def rag_answer(question, index, chunks, llm, top_k=3):
    retrieved = retrieve(question, index, chunks, top_k)

    context = build_context(retrieved)

    prompt = rag_prompt(context, question)

    response = llm(prompt)

    return {
        "answer": response[0]["generated_text"],
        "sources": retrieved
    }
