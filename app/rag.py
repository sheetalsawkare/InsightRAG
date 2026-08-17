from retrieval import retrieve
from reranker import Reranker
from llm import generate

reranker = Reranker()
def answer_question(question):
    docs = retrieve(question)

    reranked_docs = reranker.rerank(
        question,
        docs,
        top_k=5
    )
    # Context
    context = "\n\n".join(
        doc.page_content
        for doc in reranked_docs
    )

    prompt = f"""
You are an assistant answering questions about company policies.

Use ONLY the provided context.

If the answer is not in the context, say:
"I could not find the answer in the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""

    answer = generate(prompt)

    return {
        "answer": answer,
        "sources": list(
            set(
                doc.metadata["filename"]
                for doc in reranked_docs
            )
        )
    }