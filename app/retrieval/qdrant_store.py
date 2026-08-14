from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct
)

from app.retrieval.config import (
    QDRANT_PATH,
    COLLECTION_NAME,
    VECTOR_SIZE
)


class QdrantStore:

    def __init__(self):

        self.client = QdrantClient(
            path=str(QDRANT_PATH)
        )

        self.create_collection()

    # --------------------------------------------------
    # CREATE COLLECTION
    # --------------------------------------------------

    def create_collection(self):

        collections = self.client.get_collections()

        existing_collections = [
            collection.name
            for collection in collections.collections
        ]

        if COLLECTION_NAME not in existing_collections:

            self.client.create_collection(
                collection_name=COLLECTION_NAME,

                vectors_config=VectorParams(
                    size=VECTOR_SIZE,
                    distance=Distance.COSINE
                )
            )

            print(
                f"Created Qdrant collection: {COLLECTION_NAME}"
            )

    # --------------------------------------------------
    # COLLECTION INFORMATION
    # --------------------------------------------------

    def collection_info(self):

        info = self.client.get_collection(
            collection_name=COLLECTION_NAME
        )

        return info

    # --------------------------------------------------
    # INSERT CHUNKS
    # --------------------------------------------------

    def insert_chunks(self, chunks):

        points = []

        for chunk in chunks:

            point = PointStruct(

                id=chunk["point_id"],

                vector=chunk["embedding"],

                payload={

                    "chunk_id": chunk["chunk_id"],

                    "text": chunk["text"],

                    "document_id":
                        chunk["metadata"].get(
                            "document_id"
                        ),

                    "document_name":
                        chunk["metadata"].get(
                            "document_name"
                        ),

                    "document_type":
                        chunk["metadata"].get(
                            "document_type"
                        ),

                    "page_number":
                        chunk["metadata"].get(
                            "page_number"
                        ),

                    "section":
                        chunk["metadata"].get(
                            "section"
                        ),

                    "source_type":
                        chunk["metadata"].get(
                            "source_type"
                        ),

                    "sheet_name":
                        chunk["metadata"].get(
                            "sheet_name"
                        ),

                    "row_range":
                        chunk["metadata"].get(
                            "row_range"
                        ),

                    "column_range":
                        chunk["metadata"].get(
                            "column_range"
                        )
                }
            )

            points.append(point)

        if not points:
            return

        self.client.upsert(

            collection_name=COLLECTION_NAME,

            points=points
        )

    # --------------------------------------------------
    # VECTOR SEARCH
    # --------------------------------------------------

    def search(
        self,
        query_vector,
        limit=5
    ):

        results = self.client.query_points(

            collection_name=COLLECTION_NAME,

            query=query_vector,

            limit=limit
        ).points

        return results