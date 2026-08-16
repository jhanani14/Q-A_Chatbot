from app.retrieval.embeddings import embed_query
from app.retrieval.qdrant_store import QdrantStore

from app.retrieval.config import (
    DEFAULT_TOP_K
)


class Retriever:

    def __init__(self):

        self.store = QdrantStore()

    # ==================================================
    # DENSE RETRIEVAL
    # ==================================================

    def retrieve(
        self,
        query: str,
        top_k: int = DEFAULT_TOP_K
    ):

        if not query or not query.strip():

            raise ValueError(
                "Query cannot be empty."
            )

        # --------------------------------------------------
        # QUERY EMBEDDING
        # --------------------------------------------------

        query_vector = embed_query(
            query
        )

        # --------------------------------------------------
        # QDRANT VECTOR SEARCH
        # --------------------------------------------------

        results = self.store.search(
            query_vector=query_vector,
            limit=top_k
        )

        # --------------------------------------------------
        # FORMAT RESULTS
        # --------------------------------------------------

        retrieved = []

        for result in results:

            payload = result.payload or {}

            retrieved.append({

                "score":
                    float(result.score),

                "dense_score":
                    float(result.score),

                "point_id":
                    result.id,

                "chunk_id":
                    payload.get(
                        "chunk_id"
                    ),

                "text":
                    payload.get(
                        "text"
                    ),

                "document_id":
                    payload.get(
                        "document_id"
                    ),

                "document_name":
                    payload.get(
                        "document_name"
                    ),

                "document_type":
                    payload.get(
                        "document_type"
                    ),

                "page_number":
                    payload.get(
                        "page_number"
                    ),

                "section":
                    payload.get(
                        "section"
                    ),

                "source_type":
                    payload.get(
                        "source_type"
                    ),

                "sheet_name":
                    payload.get(
                        "sheet_name"
                    ),

                "row_range":
                    payload.get(
                        "row_range"
                    ),

                "column_range":
                    payload.get(
                        "column_range"
                    )
            })

        return retrieved