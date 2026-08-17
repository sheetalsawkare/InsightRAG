from langchain_chroma import Chroma

from langchain_embeddings import get_langchain_embeddings


def get_vector_store():
    """
    Create or load Chroma vector database.
    """

    embeddings = get_langchain_embeddings()

    vector_store = Chroma(
        collection_name="enterprise_docs",
        embedding_function=embeddings,
        persist_directory="./chroma_db"
    )

    return vector_store