from retrieval import retrieve
from reranker import Reranker


query = "How should employees organize project folders?"

documents = retrieve(query)

reranker = Reranker()

results = reranker.rerank(
    query,
    documents,
    top_k=10
)

for rank, (doc, score) in enumerate(results, start=1):

    print("\n" + "=" * 80)
    print(f"Rank {rank}")
    print("=" * 80)

    print(f"Score: {score:.4f}")

    print("\nMetadata:")
    print(doc.metadata)

    print("\nContent:")
    print(doc.page_content[:500])