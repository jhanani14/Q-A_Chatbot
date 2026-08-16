from app.retrieval.hybrid_retriever import (
    HybridRetriever
)

from app.retrieval.reranker import (
    Reranker
)

from app.retrieval.config import (
    RERANK_TOP_K,
    FINAL_TOP_K
)


class HybridRAGRetriever:

    def __init__(self):

        self.hybrid_retriever = (
            HybridRetriever()
        )

        self.reranker = Reranker()

    # ========================================================
    # BUILD SPARSE INDEX
    # ========================================================

    def build_index(self, chunks):

        self.hybrid_retriever.build_sparse_index(
            chunks
        )

    # ========================================================
    # FULL RETRIEVAL PIPELINE
    # ========================================================

    def retrieve(
        self,
        query,
        top_k=FINAL_TOP_K
    ):

        # ----------------------------------------------------
        # STEP 1
        # Dense + Sparse
        # ----------------------------------------------------

        hybrid_results = (
            self.hybrid_retriever.search(
                query=query,
                top_k=RERANK_TOP_K
            )
        )

        # ----------------------------------------------------
        # STEP 2
        # Reranking
        # ----------------------------------------------------

        reranked_results = (
            self.reranker.rerank(
                query=query,
                results=hybrid_results,
                top_k=top_k
            )
        )

        return reranked_results