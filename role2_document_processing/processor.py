from pathlib import Path

from .validator import validate_file

# Nandhini's processors
from .pdf_processor import process_pdf
from .docx_processor import process_docx
from .pptx_processor import process_pptx
from .txt_processor import process_txt

# YOUR enhanced processors ⭐
from .excel_processor import process_excel
from .csv_processor import process_csv


# Each file type is connected to its own processor
PROCESSORS = {
    ".pdf": process_pdf,
    ".docx": process_docx,
    ".pptx": process_pptx,
    ".txt": process_txt,

    # Your contribution ⭐
    ".xlsx": process_excel,
    ".csv": process_csv,
}


def process_document(file_path):
    """
    Main document processing entry point.

    Routes each file to the correct processor
    and returns standardized documents.
    """

    file_path = Path(file_path)

    # Step 1: Validate the file
    validate_file(file_path)

    # Step 2: Identify file extension
    extension = file_path.suffix.lower()

    # Step 3: Find the correct processor
    processor = PROCESSORS.get(extension)

    if processor is None:
        raise ValueError(
            f"No processor available for {extension}"
        )

    # Step 4: Process the document
    results = processor(file_path)

    # Step 5: Return standardized output
    return results