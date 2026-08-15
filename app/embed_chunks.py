from embeddings import get_embedding_model

def generate_chunk_embeddings(chunks):
    """
    Generate embeddings for all chunks and
    return chunk + metadata + embedding.
    """

    model = get_embedding_model()
    texts = [chunk.page_content for chunk in chunks]
    embeddings = list(model.embed(texts))
    chunk_records = []

    for idx, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        chunk_records.append(
            {
                "chunk_id": idx,
                "content": chunk.page_content,
                "source": chunk.metadata.get("source"),
                "filename": chunk.metadata.get("filename"),
                "department": chunk.metadata.get("department"),
                "file_type": chunk.metadata.get("file_type"),
                "embedding": embedding,
            }
        )

    return chunk_records