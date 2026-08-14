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
    MIN_RETRIEVAL_SCORE
)


class RAGRetrievalPipeline:

    def __init__(self):

        self.retriever = Retriever()


    # ==================================================
    # RUN RETRIEVAL PIPELINE
    # ==================================================

    def run(
        self,
        query: str,
        top_k: int = DEFAULT_TOP_K,
        document_name=None,
        document_type=None,
        source_type=None
    ):

        if not query or not query.strip():

            raise ValueError(
                "Query cannot be empty."
            )


        # ----------------------------------------------
        # STEP 1
        # Retrieve from Qdrant
        # ----------------------------------------------

        results = self.retriever.retrieve(

            query=query,

            top_k=top_k
        )


        # ----------------------------------------------
        # STEP 2
        # Apply filters
        # ----------------------------------------------

        results = apply_filters(

            results,

            document_name=document_name,

            document_type=document_type,

            source_type=source_type
        )


        # ----------------------------------------------
        # STEP 3
        # Remove low-quality results
        # ----------------------------------------------

        results = [

            result

            for result in results

            if result.get(
                "score",
                0
            ) >= MIN_RETRIEVAL_SCORE
        ]


        # ----------------------------------------------
        # STEP 4
        # Build context
        # ----------------------------------------------

        context = build_context(
            results
        )


        # ----------------------------------------------
        # STEP 5
        # Build sources
        # ----------------------------------------------

        sources = build_sources(
            results
        )


        # ----------------------------------------------
        # STEP 6
        # Return result
        # ----------------------------------------------

        return {

            "query": query,

            "context": context,

            "sources": sources,

            "retrieved_chunks": results,

            "num_results":
                len(results)
        }