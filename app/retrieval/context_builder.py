# ======================================================
# BUILD CONTEXT
# ======================================================

def build_context(results):

    if not results:

        return ""


    context_parts = []


    for index, result in enumerate(
        results,
        start=1
    ):

        text = result.get(
            "text",
            ""
        )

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


        context_parts.append(

            f"[Context {index}]\n"
            f"{source_string}\n"
            f"{text}"
        )


    return "\n\n".join(
        context_parts
    )


# ======================================================
# BUILD SOURCES
# ======================================================

def build_sources(results):

    sources = []


    for result in results:

        source = {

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

            "document_type":
                result.get(
                    "document_type"
                ),

            "page":
                result.get(
                    "page_number"
                ),

            "section":
                result.get(
                    "section"
                ),

            "source_type":
                result.get(
                    "source_type"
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

            "score":
                result.get(
                    "score"
                )
        }

        sources.append(source)


    return sources