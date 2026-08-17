from retrieval import retrieve


query = "How should employees organize project folders?"

results = retrieve(query, k=5)

for i, doc in enumerate(results, start=1):
    print("\n" + "=" * 80)
    print(f"Result {i}")
    print("=" * 80)

    print("Metadata:")
    print(doc.metadata)

    print("\nContent:")
    print(doc.page_content[:500])