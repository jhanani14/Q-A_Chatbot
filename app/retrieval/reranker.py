# ============================================================
# BGE RERANKER
# ============================================================

class Reranker:
    """
    Reranker component.

    If a BGE reranker model is supplied:
        Query + candidate chunks
            ↓
        BGE Reranker
            ↓
        Relevance scores
            ↓
        Reranked results

    If no model is supplied:
        Existing Hybrid/RRF ranking is preserved.
    """

    def __init__(self, model=None):
        """
        Parameters
        ----------
        model:
            Loaded BGE reranker model.

            Example:
                FlagReranker(
                    "BAAI/bge-reranker-v2-m3"
                )
        """

        self.model = model

    # ========================================================
    # RERANK
    # ========================================================

    def rerank(
        self,
        query,
        results,
        top_k=5
    ):
        """
        Rerank retrieved candidate chunks.
        """

        if not results:
            return []

        # ====================================================
        # FALLBACK — NO RERANKER MODEL
        # ====================================================

        if self.model is None:

            ranked = sorted(
                results,
                key=lambda x: x.get(
                    "hybrid_score",
                    x.get(
                        "rrf_score",
                        0.0
                    )
                ),
                reverse=True
            )

            for result in ranked:

                final_score = result.get(
                    "hybrid_score",
                    result.get(
                        "rrf_score",
                        0.0
                    )
                )

                result["reranker_score"] = None

                result["score"] = final_score

            return ranked[:top_k]

        # ====================================================
        # PREPARE QUERY-DOCUMENT PAIRS
        # ====================================================

        pairs = []

        for result in results:

            text = result.get(
                "text",
                ""
            )

            pairs.append(
                [
                    query,
                    text
                ]
            )

        # ====================================================
        # BGE RERANKER
        # ====================================================

        scores = self.model.compute_score(
            pairs,
            normalize=True
        )

        # ====================================================
        # HANDLE SINGLE SCORE
        # ====================================================

        if not isinstance(
            scores,
            list
        ):

            scores = [scores]

        # ====================================================
        # ATTACH RERANKER SCORES
        # ====================================================

        reranked = []

        for result, score in zip(
            results,
            scores
        ):

            item = result.copy()

            item["reranker_score"] = float(
                score
            )

            # The reranker score becomes
            # the final ranking score.

            item["score"] = float(
                score
            )

            reranked.append(
                item
            )

        # ====================================================
        # SORT BY RERANKER SCORE
        # ====================================================

        reranked.sort(
            key=lambda x: x.get(
                "reranker_score",
                0.0
            ),
            reverse=True
        )

        # ====================================================
        # FINAL TOP-K
        # ====================================================

        return reranked[:top_k]