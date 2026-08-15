from pathlib import Path

from docx import Document


def process_docx(file_path):
    """
    Extract paragraphs and tables from a DOCX document.
    """

    file_path = Path(file_path)

    document = Document(file_path)

    results = []
    current_section = None

    # Extract paragraphs
    for paragraph in document.paragraphs:

        text = paragraph.text.strip()

        if not text:
            continue

        style_name = paragraph.style.name.lower()

        if "heading" in style_name:
            current_section = text

        results.append(
            {
                "content": text,
                "source": file_path.name,
                "file_type": "docx",
                "page": None,
                "section": current_section,
                "slide": None,
                "sheet": None,
                "row": None,
            }
        )

    # Extract tables
    for table_index, table in enumerate(document.tables, start=1):

        for row_index, row in enumerate(table.rows, start=1):

            values = [
                cell.text.strip()
                for cell in row.cells
            ]

            content = " | ".join(values).strip()

            if not content:
                continue

            results.append(
                {
                    "content": content,
                    "source": file_path.name,
                    "file_type": "docx",
                    "page": None,
                    "section": current_section,
                    "slide": None,
                    "sheet": None,
                    "row": row_index,
                }
            )

    return results