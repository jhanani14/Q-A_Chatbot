# ============================================================
# BUILD CONTEXT
# ============================================================

def build_context(results):

    if not results:
        return ""

    context_parts = []

    for index, result in enumerate(
        results,
        start=1
    ):

        # --------------------------------------------------
        # TEXT
        # --------------------------------------------------

        text = result.get(
            "text",
            ""
        )

        # --------------------------------------------------
        # DOCUMENT METADATA
        # --------------------------------------------------

        document_name = result.get(
            "document_name"
        )

        page_number = result.get(
            "page_number"
        )

        section = result.get(
            "section"
        )

        sheet_name = result.get(
            "sheet_name"
        )

        row_range = result.get(
            "row_range"
        )

        column_range = result.get(
            "column_range"
        )

        # --------------------------------------------------
        # SOURCE INFORMATION
        # --------------------------------------------------

        source_info = []

        if document_name:
            source_info.append(
                f"Document: {document_name}"
            )

        if page_number is not None:
            source_info.append(
                f"Page: {page_number}"
            )

        if section:
            source_info.append(
                f"Section: {section}"
            )

        if sheet_name:
            source_info.append(
                f"Sheet: {sheet_name}"
            )

        if row_range:
            source_info.append(
                f"Rows: {row_range}"
            )

        if column_range:
            source_info.append(
                f"Columns: {column_range}"
            )

        source_string = " | ".join(
            source_info
        )

        # --------------------------------------------------
        # RETRIEVAL SCORES
        # --------------------------------------------------

        dense_score = result.get(
            "dense_score"
        )

        bm25_score = result.get(
            "bm25_score"
        )

        # Support both names for safety
        hybrid_score = result.get(
            "hybrid_score",
            result.get(
                "rrf_score"
            )
        )

        reranker_score = result.get(
            "reranker_score"
        )

        final_score = result.get(
            "score"
        )

        # --------------------------------------------------
        # SCORE INFORMATION
        # --------------------------------------------------

        score_info = []

        if dense_score is not None:

            score_info.append(
                f"Dense: {float(dense_score):.4f}"
            )

        if bm25_score is not None:

            score_info.append(
                f"BM25: {float(bm25_score):.4f}"
            )

        if hybrid_score is not None:

            score_info.append(
                f"Hybrid: {float(hybrid_score):.4f}"
            )

        if reranker_score is not None:

            score_info.append(
                f"Reranker: {float(reranker_score):.4f}"
            )

        if final_score is not None:

            score_info.append(
                f"Final: {float(final_score):.4f}"
            )

        score_string = ""

        if score_info:

            score_string = (
                "\nScores: "
                + " | ".join(score_info)
            )

        # --------------------------------------------------
        # BUILD CONTEXT BLOCK
        # --------------------------------------------------

        context_parts.append(

            f"[Context {index}]\n"
            f"{source_string}"
            f"{score_string}\n"
            f"{text}"
        )

    # --------------------------------------------------
    # COMBINE ALL CONTEXTS
    # --------------------------------------------------

    return "\n\n".join(
        context_parts
    )


# ============================================================
# BUILD SOURCES
# ============================================================

def build_sources(results):

    sources = []

    for result in results:

        # --------------------------------------------------
        # SUPPORT BOTH HYBRID SCORE NAMES
        # --------------------------------------------------

        hybrid_score = result.get(
            "hybrid_score",
            result.get(
                "rrf_score"
            )
        )

        # --------------------------------------------------
        # SOURCE OBJECT
        # --------------------------------------------------

        source = {

            # --------------------------------------------------
            # IDENTIFICATION
            # --------------------------------------------------

            "chunk_id":
                result.get(
                    "chunk_id"
                ),

            "file":
                result.get(
                    "document_name"
                ),

            "document_id":
                result.get(
                    "document_id"
                ),

            # --------------------------------------------------
            # DOCUMENT TYPE
            # --------------------------------------------------

            "document_type":
                result.get(
                    "document_type"
                ),

            # --------------------------------------------------
            # LOCATION
            # --------------------------------------------------

            "page":
                result.get(
                    "page_number"
                ),

            "section":
                result.get(
                    "section"
                ),

            "sheet":
                result.get(
                    "sheet_name"
                ),

            "row_range":
                result.get(
                    "row_range"
                ),

            "column_range":
                result.get(
                    "column_range"
                ),

            # --------------------------------------------------
            # SOURCE TYPE
            # --------------------------------------------------

            "source_type":
                result.get(
                    "source_type"
                ),

            # --------------------------------------------------
            # FINAL SCORE
            # --------------------------------------------------

            "score":
                result.get(
                    "score"
                ),

            # --------------------------------------------------
            # DENSE SCORE
            # --------------------------------------------------

            "dense_score":
                result.get(
                    "dense_score"
                ),

            # --------------------------------------------------
            # BM25 SCORE
            # --------------------------------------------------

            "bm25_score":
                result.get(
                    "bm25_score"
                ),

            # --------------------------------------------------
            # HYBRID / RRF SCORE
            # --------------------------------------------------

            "hybrid_score":
                hybrid_score,

            # --------------------------------------------------
            # RERANKER SCORE
            # --------------------------------------------------

            "reranker_score":
                result.get(
                    "reranker_score"
                )
        }

        sources.append(
            source
        )

    return sources