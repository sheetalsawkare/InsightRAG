def print_chunk_samples(chunks, n=3):
    for i, chunk in enumerate(chunks[:n]):
        print("\n" + "=" * 80)
        print(f"Chunk {i+1}")
        print("=" * 80)

        print("Metadata:")
        print(chunk.metadata)

        print("\nContent:")
        print(chunk.page_content[:500])