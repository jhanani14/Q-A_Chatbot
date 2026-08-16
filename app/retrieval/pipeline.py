# ============================================================
# RAG RETRIEVAL PIPELINE
# ============================================================

from app.retrieval.retriever import Retriever

from app.retrieval.filters import (
    apply_filters
)

from app.retrieval.context_builder import (
    build_context,
    build_sources
)

from app.retrieval.config import (
    DEFAULT_TOP_K,
    MIN_RETRIEVAL_SCORE,
    MAX_CONTEXT_CHUNKS
)


class RAGRetrievalPipeline:
    """
    Complete retrieval pipeline.

    Pipeline:

        User Query
             ↓
       Dense + BM25
             ↓
         RRF Fusion
             ↓
      Metadata Filtering
             ↓
       BGE Reranker
             ↓
        Final Top-K
             ↓
       Context Builder
             ↓
        Source Builder
    """

    def __init__(
        self,
        hybrid_retriever=None,
        reranker=None
    ):

        # --------------------------------------------------
        # HYBRID RETRIEVER
        # --------------------------------------------------

        self.hybrid_retriever = hybrid_retriever

        # --------------------------------------------------
        # RERANKER
        # --------------------------------------------------

        self.reranker = reranker

        # --------------------------------------------------
        # DENSE RETRIEVER
        # --------------------------------------------------
        #
        # Only create this when hybrid retrieval
        # is NOT being used.
        #
        # This also avoids creating multiple local
        # Qdrant clients and causing storage-lock errors.
        # --------------------------------------------------

        self.retriever = None

        if self.hybrid_retriever is None:

            self.retriever = Retriever()

    # ========================================================
    # RUN PIPELINE
    # ========================================================

    def run(
        self,
        query: str,
        top_k: int = DEFAULT_TOP_K,
        document_name=None,
        document_type=None,
        source_type=None
    ):

        # --------------------------------------------------
        # STEP 1 — VALIDATE QUERY
        # --------------------------------------------------

        if not query or not query.strip():

            raise ValueError(
                "Query cannot be empty."
            )

        query = query.strip()

        # --------------------------------------------------
        # STEP 2 — RETRIEVAL
        # --------------------------------------------------
        #
        # Hybrid mode:
        #
        #       BGE-M3
        #          +
        #        BM25
        #          ↓
        #         RRF
        #
        # Dense-only mode:
        #
        #       BGE-M3
        #          ↓
        #       Qdrant
        #
        # --------------------------------------------------

        if self.hybrid_retriever is not None:

            results = self.hybrid_retriever.retrieve(
                query=query,
                top_k=top_k
            )

        else:

            results = self.retriever.retrieve(
                query=query,
                top_k=top_k
            )

        # --------------------------------------------------
        # STEP 3 — METADATA FILTERING
        # --------------------------------------------------

        results = apply_filters(
            results,
            document_name=document_name,
            document_type=document_type,
            source_type=source_type
        )

        # --------------------------------------------------
        # STEP 4 — SCORE FILTERING
        # --------------------------------------------------
        #
        # For hybrid results:
        #     use RRF score
        #
        # For dense results:
        #     use Qdrant score
        #
        # --------------------------------------------------

        filtered_results = []

        for result in results:

            if "rrf_score" in result:

                retrieval_score = result.get(
                    "rrf_score",
                    0.0
                )

            else:

                retrieval_score = result.get(
                    "score",
                    0.0
                )

            if retrieval_score >= MIN_RETRIEVAL_SCORE:

                filtered_results.append(
                    result
                )

        results = filtered_results

        # --------------------------------------------------
        # STEP 5 — BGE RERANKING
        # --------------------------------------------------
        #
        # Candidate chunks from hybrid retrieval are passed
        # to the BGE reranker.
        #
        # Query + Chunk Text
        #        ↓
        # BGE Reranker
        #        ↓
        # Reranker Score
        #
        # --------------------------------------------------

        if self.reranker is not None:

            results = self.reranker.rerank(
                query=query,
                results=results,
                top_k=top_k
            )

        # --------------------------------------------------
        # STEP 6 — FINAL TOP-K
        # --------------------------------------------------

        results = results[
            :MAX_CONTEXT_CHUNKS
        ]

        # --------------------------------------------------
        # STEP 7 — BUILD CONTEXT
        # --------------------------------------------------

        context = build_context(
            results
        )

        # --------------------------------------------------
        # STEP 8 — BUILD SOURCES
        # --------------------------------------------------

        sources = build_sources(
            results
        )

        # --------------------------------------------------
        # STEP 9 — RETURN COMPLETE RESULT
        # --------------------------------------------------

        return {

            "query": query,

            "context": context,

            "sources": sources,

            "retrieved_chunks": results,

            "num_results": len(results)
        }