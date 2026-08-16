# ============================================================
# FILTER BY DOCUMENT
# ============================================================

def filter_by_document(
    results,
    document_name=None
):

    if not document_name:
        return results

    return [
        result
        for result in results
        if result.get("document_name") == document_name
    ]


# ============================================================
# FILTER BY DOCUMENT TYPE
# ============================================================

def filter_by_document_type(
    results,
    document_type=None
):

    if not document_type:
        return results

    return [
        result
        for result in results
        if result.get("document_type") == document_type
    ]


# ============================================================
# FILTER BY SOURCE TYPE
# ============================================================

def filter_by_source_type(
    results,
    source_type=None
):

    if not source_type:
        return results

    return [
        result
        for result in results
        if result.get("source_type") == source_type
    ]


# ============================================================
# REMOVE DUPLICATES
# ============================================================

def remove_duplicates(results):

    seen = set()

    unique_results = []

    for result in results:

        chunk_id = result.get("chunk_id")

        # If chunk_id is missing,
        # keep the result instead of treating
        # every missing ID as the same chunk.

        if chunk_id is None:

            unique_results.append(result)

            continue

        if chunk_id in seen:
            continue

        seen.add(chunk_id)

        unique_results.append(result)

    return unique_results


# ============================================================
# SORT BY SCORE
# ============================================================

def sort_by_score(
    results,
    score_key="reranker_score"
):

    return sorted(
        results,
        key=lambda result: result.get(
            score_key,
            0.0
        ),
        reverse=True
    )


# ============================================================
# APPLY ALL FILTERS
# ============================================================

def apply_filters(
    results,
    document_name=None,
    document_type=None,
    source_type=None
):

    # --------------------------------------------------------
    # Document filter
    # --------------------------------------------------------

    results = filter_by_document(
        results,
        document_name
    )

    # --------------------------------------------------------
    # Document type filter
    # --------------------------------------------------------

    results = filter_by_document_type(
        results,
        document_type
    )

    # --------------------------------------------------------
    # Source type filter
    # --------------------------------------------------------

    results = filter_by_source_type(
        results,
        source_type
    )

    # --------------------------------------------------------
    # Remove duplicate chunks
    # --------------------------------------------------------

    results = remove_duplicates(
        results
    )

    return results