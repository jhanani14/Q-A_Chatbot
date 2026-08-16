from app.retrieval.reranker import Reranker


def main():

    print("\n==============================")
    print("RERANKER TEST")
    print("==============================")

    # --------------------------------
    # Temporary hybrid results
    # --------------------------------

    results = [
        {
            "chunk_id": "chunk_001",
            "text": "The company's revenue in 2025 was ₹850 crore.",
            "document_name": "Annual_Report.pdf",
            "page_number": 41,
            "rrf_score": 0.030
        },
        {
            "chunk_id": "chunk_002",
            "text": "Revenue increased by approximately 21.4 percent.",
            "document_name": "Annual_Report.pdf",
            "page_number": 42,
            "rrf_score": 0.028
        },
        {
            "chunk_id": "chunk_003",
            "text": "The company's revenue in 2024 was ₹700 crore.",
            "document_name": "Annual_Report.pdf",
            "page_number": 40,
            "rrf_score": 0.025
        }
    ]

    query = "What was the company's revenue in 2025?"

    # --------------------------------
    # Create reranker
    # --------------------------------

    reranker = Reranker()

    # --------------------------------
    # Rerank
    # --------------------------------

    results = reranker.rerank(
        query=query,
        results=results,
        top_k=3
    )

    # --------------------------------
    # Display
    # --------------------------------

    print("\nQuery:")
    print(query)

    print("\n==============================")
    print("RERANKED RESULTS")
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
            "RRF Score:",
            result.get("rrf_score")
        )

        print(
            "Reranker Score:",
            result.get(
                "reranker_score",
                "Not available yet"
            )
        )

        print(
            "Page:",
            result.get("page_number")
        )


if __name__ == "__main__":
    main()