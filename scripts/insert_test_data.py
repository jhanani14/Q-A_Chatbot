from app.retrieval.embeddings import embed_text
from app.retrieval.qdrant_store import QdrantStore


def main():

    print("Starting test data insertion...")

    # --------------------------------------------------
    # Test chunks
    # --------------------------------------------------

    texts = [
        "The company's revenue in 2024 was ₹700 crore.",
        "The company's revenue in 2025 was ₹850 crore.",
        "Revenue increased by approximately 21.4 percent from 2024 to 2025.",
        "The company launched Product A in 2025."
    ]

    chunks = []

    for index, text in enumerate(texts):

        print(f"Creating embedding for chunk {index + 1}...")

        embedding = embed_text(text)

        chunk = {

            "point_id": index + 1,

            "chunk_id": f"test_chunk_{index + 1}",

            "text": text,

            "embedding": embedding,

            "metadata": {

                "document_id": "test_document_001",

                "document_name": "Annual_Report.pdf",

                "document_type": "pdf",

                "page_number": 40 + index,

                "section": "Financial Information",

                "source_type": "document",

                "sheet_name": None,

                "row_range": None,

                "column_range": None
            }
        }

        chunks.append(chunk)

    # --------------------------------------------------
    # Insert into Qdrant
    # --------------------------------------------------

    print()
    print("Connecting to Qdrant...")

    store = QdrantStore()

    print("Inserting chunks...")

    store.insert_chunks(chunks)

    print()
    print(f"Inserted {len(chunks)} chunks into Qdrant.")

    # --------------------------------------------------
    # Verify collection
    # --------------------------------------------------

    info = store.collection_info()

    print()
    print("Qdrant collection after insertion:")
    print(info)


if __name__ == "__main__":
    main()