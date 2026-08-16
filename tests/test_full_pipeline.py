# ============================================================
# FULL HYBRID RAG PIPELINE TEST
# ============================================================

from app.retrieval.retriever import Retriever
from app.retrieval.bm25_retriever import BM25Retriever
from app.retrieval.hybrid_retriever import HybridRetriever
from app.retrieval.reranker import Reranker
from app.retrieval.pipeline import RAGRetrievalPipeline

from FlagEmbedding import FlagReranker


# ============================================================
# TEST CHUNKS FOR BM25
# ============================================================

TEST_CHUNKS = [

    {
        "chunk_id": "test_chunk_1",
        "text": "The company's revenue in 2024 was ₹700 crore.",
        "document_name": "Annual_Report.pdf",
        "document_id": "test_document_001",
        "document_type": "pdf",
        "page_number": 40,
        "section": "Financial Information",
        "source_type": "document"
    },

    {
        "chunk_id": "test_chunk_2",
        "text": "The company's revenue in 2025 was ₹850 crore.",
        "document_name": "Annual_Report.pdf",
        "document_id": "test_document_001",
        "document_type": "pdf",
        "page_number": 41,
        "section": "Financial Information",
        "source_type": "document"
    },

    {
        "chunk_id": "test_chunk_3",
        "text": "Revenue increased by approximately 21.4 percent from 2024 to 2025.",
        "document_name": "Annual_Report.pdf",
        "document_id": "test_document_001",
        "document_type": "pdf",
        "page_number": 42,
        "section": "Financial Information",
        "source_type": "document"
    },

    {
        "chunk_id": "test_chunk_4",
        "text": "The company launched Product A in 2025.",
        "document_name": "Annual_Report.pdf",
        "document_id": "test_document_001",
        "document_type": "pdf",
        "page_number": 43,
        "section": "Financial Information",
        "source_type": "document"
    }
]


def main():

    print()
    print("=" * 60)
    print("FULL HYBRID RAG PIPELINE TEST")
    print("=" * 60)

    # ========================================================
    # STEP 1 — CREATE DENSE RETRIEVER
    # ========================================================

    print()
    print("1. Creating dense retriever...")

    dense_retriever = Retriever()

    print("Dense retriever created.")

    # ========================================================
    # STEP 2 — CREATE BM25 RETRIEVER
    # ========================================================

    print()
    print("2. Creating BM25 retriever...")

    bm25_retriever = BM25Retriever(
        chunks=TEST_CHUNKS
    )

    print("BM25 retriever created.")

    print(
        f"BM25 indexed chunks: "
        f"{len(TEST_CHUNKS)}"
    )

    # ========================================================
    # STEP 3 — CREATE HYBRID RETRIEVER
    # ========================================================

    print()
    print("3. Creating hybrid retriever...")

    hybrid_retriever = HybridRetriever(
        dense_retriever=dense_retriever,
        bm25_retriever=bm25_retriever
    )

    print("Hybrid retriever created.")

    # ========================================================
    # STEP 4 — LOAD BGE RERANKER
    # ========================================================

    print()
    print("4. Loading BGE reranker...")

    print(
        "Model: "
        "BAAI/bge-reranker-v2-m3"
    )

    bge_model = FlagReranker(
        "BAAI/bge-reranker-v2-m3",
        use_fp16=False
    )

    print("BGE reranker loaded successfully.")

    # ========================================================
    # STEP 5 — CREATE RERANKER COMPONENT
    # ========================================================

    print()
    print("5. Creating reranker component...")

    reranker = Reranker(
        model=bge_model
    )

    print("Reranker created.")

    # ========================================================
    # STEP 6 — CREATE FULL RAG PIPELINE
    # ========================================================

    print()
    print("6. Creating RAG pipeline...")

    pipeline = RAGRetrievalPipeline(
        hybrid_retriever=hybrid_retriever,
        reranker=reranker
    )

    print("RAG pipeline created.")

    # ========================================================
    # STEP 7 — QUERY
    # ========================================================

    query = (
        "What was the company's revenue in 2024?"
    )

    print()
    print("=" * 60)
    print("QUERY")
    print("=" * 60)

    print(query)

    # ========================================================
    # STEP 8 — RUN PIPELINE
    # ========================================================

    print()
    print("Running full pipeline...")

    result = pipeline.run(
        query=query,
        top_k=5
    )

    # ========================================================
    # STEP 9 — DISPLAY FINAL CONTEXT
    # ========================================================

    print()
    print("=" * 60)
    print("FINAL CONTEXT")
    print("=" * 60)

    print(
        result["context"]
    )

    # ========================================================
    # STEP 10 — DISPLAY FINAL SOURCES
    # ========================================================

    print()
    print("=" * 60)
    print("FINAL SOURCES")
    print("=" * 60)

    for index, source in enumerate(
        result["sources"],
        start=1
    ):

        print()
        print(f"Source {index}")

        print(
            f"Chunk ID: "
            f"{source.get('chunk_id')}"
        )

        print(
            f"Document: "
            f"{source.get('file')}"
        )

        print(
            f"Page: "
            f"{source.get('page')}"
        )

        print(
            f"Dense Score: "
            f"{source.get('dense_score')}"
        )

        print(
            f"BM25 Score: "
            f"{source.get('bm25_score')}"
        )

        print(
            f"Hybrid/RRF Score: "
            f"{source.get('hybrid_score')}"
        )

        print(
            f"Reranker Score: "
            f"{source.get('reranker_score')}"
        )

        print(
            f"Final Score: "
            f"{source.get('score')}"
        )

    # ========================================================
    # STEP 11 — SUMMARY
    # ========================================================

    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)

    print(
        "Number of final results:",
        result["num_results"]
    )

    print()
    print("Full pipeline test completed.")


if __name__ == "__main__":
    main()