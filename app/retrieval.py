from vector_store import get_vector_store

def retrieve(query, k=5):
    """
    Retrieve top-k similar chunks.
    """

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query,
        k=k
    )

    return results