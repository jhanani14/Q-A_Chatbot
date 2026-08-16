class HybridRetriever:
    """
    Hybrid retrieval combining:

        1. Dense retrieval
        2. BM25 sparse retrieval
        3. Reciprocal Rank Fusion (RRF)

    Dense retrieval:
        BGE-M3 -> Qdrant

    Sparse retrieval:
        BM25

    Output:
        Hybrid-ranked chunks with:
        - dense_score
        - bm25_score
        - hybrid_score
        - dense_rank
        - bm25_rank
    """

    def __init__(
        self,
        dense_retriever,
        bm25_retriever,
        rrf_k=60
    ):
        self.dense_retriever = dense_retriever
        self.bm25_retriever = bm25_retriever
        self.rrf_k = rrf_k

    # ==================================================
    # RETRIEVE
    # ==================================================

    def retrieve(
        self,
        query,
        top_k=5
    ):
        if not query or not query.strip():
            raise ValueError(
                "Query cannot be empty."
            )

        query = query.strip()

        # --------------------------------------------------
        # Retrieve more candidates from both systems
        # --------------------------------------------------

        candidate_k = max(top_k * 2, 10)

        dense_results = self.dense_retriever.retrieve(
            query=query,
            top_k=candidate_k
        )

        sparse_results = self.bm25_retriever.retrieve(
            query=query,
            top_k=candidate_k
        )

        fused = {}

        # ==================================================
        # DENSE RESULTS
        # ==================================================

        for rank, result in enumerate(
            dense_results,
            start=1
        ):

            chunk_id = result.get("chunk_id")

            if not chunk_id:
                continue

            if chunk_id not in fused:

                fused[chunk_id] = {
                    "result": result.copy(),

                    "dense_rank": rank,

                    "bm25_rank": None,

                    "dense_score": float(
                        result.get(
                            "score",
                            0.0
                        )
                    ),

                    "bm25_score": 0.0,

                    "hybrid_score": 0.0
                }

            # RRF contribution from dense search

            fused[chunk_id]["hybrid_score"] += (
                1.0 /
                (self.rrf_k + rank)
            )

        # ==================================================
        # BM25 RESULTS
        # ==================================================

        for rank, result in enumerate(
            sparse_results,
            start=1
        ):

            chunk_id = result.get("chunk_id")

            if not chunk_id:
                continue

            if chunk_id not in fused:

                fused[chunk_id] = {
                    "result": result.copy(),

                    "dense_rank": None,

                    "bm25_rank": rank,

                    "dense_score": 0.0,

                    "bm25_score": float(
                        result.get(
                            "bm25_score",
                            0.0
                        )
                    ),

                    "hybrid_score": 0.0
                }

            else:

                fused[chunk_id]["bm25_rank"] = rank

                fused[chunk_id]["bm25_score"] = float(
                    result.get(
                        "bm25_score",
                        0.0
                    )
                )

            # RRF contribution from BM25

            fused[chunk_id]["hybrid_score"] += (
                1.0 /
                (self.rrf_k + rank)
            )

        # ==================================================
        # SORT USING HYBRID / RRF SCORE
        # ==================================================

        ranked_results = sorted(
            fused.values(),
            key=lambda item: item["hybrid_score"],
            reverse=True
        )

        # ==================================================
        # BUILD FINAL RESULTS
        # ==================================================

        final_results = []

        for item in ranked_results[:top_k]:

            result = item["result"].copy()

            result["dense_score"] = (
                item["dense_score"]
            )

            result["bm25_score"] = (
                item["bm25_score"]
            )

            # Important:
            # hybrid_score is the RRF score

            result["hybrid_score"] = (
                item["hybrid_score"]
            )

            # Keep rrf_score as alias for compatibility

            result["rrf_score"] = (
                item["hybrid_score"]
            )

            result["dense_rank"] = (
                item["dense_rank"]
            )

            result["bm25_rank"] = (
                item["bm25_rank"]
            )

            # Before reranking, final score is
            # the hybrid score

            result["score"] = (
                item["hybrid_score"]
            )

            final_results.append(result)

        return final_results