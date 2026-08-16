from app.retrieval.bm25_retriever import BM25Retriever


def main():

    print("\n==============================")
    print("BM25 TEST")
    print("==============================")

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

    retriever = BM25Retriever(
        chunks=chunks
    )

    query = "revenue 2025"

    results = retriever.retrieve(
        query=query,
        top_k=3
    )

    print("\nQuery:")
    print(query)

    print("\n==============================")
    print("BM25 RESULTS")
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
            "BM25 Score:",
            result.get("bm25_score")
        )

        print(
            "Document:",
            result.get("document_name")
        )

        print(
            "Page:",
            result.get("page_number")
        )


if __name__ == "__main__":
    main()