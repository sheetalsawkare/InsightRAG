from vector_store import get_vector_store


def index_chunks(chunks):
    """
    Store chunks in ChromaDB.
    """

    vector_store = get_vector_store()

    vector_store.add_documents(chunks)

    print(
        f"Indexed {len(chunks)} chunks successfully."
    )