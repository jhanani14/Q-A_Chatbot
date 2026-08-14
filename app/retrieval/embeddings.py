from app.retrieval.config import VECTOR_SIZE


def create_dummy_embedding(text: str):

    vector = [0.0] * VECTOR_SIZE

    text = text.lower()

    if "revenue" in text:
        vector[0] = 1.0

    elif "product" in text:
        vector[1] = 1.0

    elif "financial" in text:
        vector[2] = 1.0

    else:
        vector[3] = 1.0

    return vector


def embed_query(query: str):

    return create_dummy_embedding(query)


def embed_text(text: str):

    return create_dummy_embedding(text)