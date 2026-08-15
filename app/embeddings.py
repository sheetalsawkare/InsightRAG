from fastembed import TextEmbedding

def get_embedding_model():
    model = TextEmbedding(
        model_name="BAAI/bge-small-en-v1.5"
    )

    return model