from pathlib import Path


def process_txt(file_path):
    """
    Extract text from a TXT file.
    """

    file_path = Path(file_path)

    with open(
        file_path,
        "r",
        encoding="utf-8-sig"
    ) as file:

        text = file.read().strip()

    if not text:
        return []

    return [
        {
            "content": text,
            "source": file_path.name,
            "file_type": "txt",
            "page": None,
            "section": None,
            "slide": None,
            "sheet": None,
            "row": None,
        }
    ]