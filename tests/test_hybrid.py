from app.retrieval.bm25_retriever import BM25Retriever
from app.retrieval.hybrid_retriever import HybridRetriever


class FakeDenseRetriever:
    """
    Temporary dense retriever for testing.

    Later this will be your real Qdrant + BGE-M3
    dense retriever.
    """

    def retrieve(self, query, top_k=5):

        results = [
            {
                "chunk_id": "chunk_001",
                "text": "The company's revenue in 2025 was ₹850 crore.",
                "document_name": "Annual_Report.pdf",
                "page_number": 41,
                "score": 0.95
            },
            {
                "chunk_id": "chunk_002",
                "text": "Revenue increased by approximately 21.4 percent.",
                "document_name": "Annual_Report.pdf",
                "page_number": 42,
                "score": 0.91
            },
            {
                "chunk_id": "chunk_003",
                "text": "The company's revenue in 2024 was ₹700 crore.",
                "document_name": "Annual_Report.pdf",
                "page_number": 40,
                "score": 0.87
            }
        ]

        return results[:top_k]


def main():

    print("\n==============================")
    print("HYBRID RETRIEVAL TEST")
    print("==============================")

    # --------------------------------
    # Test chunks for BM25
    # --------------------------------

    chunks = [
        {
            "chunk_id": "chunk_001",
            "text": "The company's revenue in 2025 was ₹850 crore.",
            "document_name": "Annual_Report.pdf",
            "page_number": 41
        },
        {
            "chunk_id": "chunk_002",
            "text": "Revenue increased by approximately 21.4 percent.",
            "document_name": "Annual_Report.pdf",
            "page_number": 42
        },
        {
            "chunk_id": "chunk_003",
            "text": "The company's revenue in 2024 was ₹700 crore.",
            "document_name": "Annual_Report.pdf",
            "page_number": 40
        },
        {
            "chunk_id": "chunk_004",
            "text": "The company opened five new offices.",
            "document_name": "Company_Overview.pdf",
            "page_number": 10
        }
    ]

    # --------------------------------
    # Create BM25 retriever
    # --------------------------------

    bm25 = BM25Retriever(
        chunks=chunks
    )

    # --------------------------------
    # Create temporary dense retriever
    # --------------------------------

    dense = FakeDenseRetriever()

    # --------------------------------
    # Create hybrid retriever
    # --------------------------------

    hybrid = HybridRetriever(
        dense_retriever=dense,
        bm25_retriever=bm25
    )

    # --------------------------------
    # Query
    # --------------------------------

    query = "What was the company's revenue in 2025?"

    results = hybrid.retrieve(
        query=query,
        top_k=3
    )

    # --------------------------------
    # Display results
    # --------------------------------

    print("\nQuery:")
    print(query)

    print("\n==============================")
    print("HYBRID RESULTS")
    print("==============================")

    for index, result in enumerate(
        results,
        start=1
    ):

        print(f"\nResult {index}")

        print(
            "Chunk ID:",
            result.get("chunk_id")
        )

        print(
            "Text:",
            result.get("text")
        )

        print(
            "Dense Score:",
            result.get("dense_score")
        )

        print(
            "BM25 Score:",
            result.get("bm25_score")
        )

        print(
            "RRF Score:",
            result.get("rrf_score")
        )

        print(
            "Dense Rank:",
            result.get("dense_rank")
        )

        print(
            "BM25 Rank:",
            result.get("bm25_rank")
        )


if __name__ == "__main__":
    main()