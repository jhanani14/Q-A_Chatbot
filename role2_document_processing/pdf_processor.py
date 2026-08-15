from pathlib import Path
import fitz

from .image_processor import describe_image
from .clip_processor import compare_image_with_text


def _detect_pdf_section(page):
    """
    Try to identify a likely section heading from the PDF.
    """

    try:
        blocks = page.get_text("dict")["blocks"]

        candidates = []

        for block in blocks:

            if "lines" not in block:
                continue

            for line in block["lines"]:

                spans = line.get("spans", [])

                if not spans:
                    continue

                text = " ".join(
                    span.get("text", "").strip()
                    for span in spans
                ).strip()

                if not text:
                    continue

                max_size = max(
                    span.get("size", 0)
                    for span in spans
                )

                candidates.append(
                    (max_size, text)
                )

        if not candidates:
            return None

        candidates.sort(
            reverse=True,
            key=lambda item: item[0]
        )

        section = candidates[0][1]

        if len(section) > 150:
            return None

        return section

    except Exception:
        return None


def process_pdf(file_path):
    """
    Extract text and images from a PDF.

    Text is extracted page by page.

    Images are:
    1. Extracted from the PDF
    2. Described using BLIP
    3. Compared with the BLIP description using CLIP
    """

    file_path = Path(file_path)

    results = []

    with fitz.open(file_path) as document:

        for page_number, page in enumerate(
            document,
            start=1
        ):

            # --------------------------------
            # 1. Extract text
            # --------------------------------

            content = page.get_text("text").strip()

            section = _detect_pdf_section(page)

            if content:

                results.append(
                    {
                        "content": content,
                        "source": file_path.name,
                        "file_type": "pdf",
                        "page": page_number,
                        "section": section,
                        "slide": None,
                        "sheet": None,
                        "row": None,
                    }
                )

            # --------------------------------
            # 2. Extract images
            # --------------------------------

            images = page.get_images(
                full=True
            )

            for image_number, image_info in enumerate(
                images,
                start=1
            ):

                try:

                    xref = image_info[0]

                    image_data = document.extract_image(
                        xref
                    )

                    image_bytes = image_data["image"]
                    image_extension = image_data["ext"]

                    image_path = (
                        file_path.parent
                        / f"{file_path.stem}_page_{page_number}_image_{image_number}.{image_extension}"
                    )

                    with open(
                        image_path,
                        "wb"
                    ) as image_file:

                        image_file.write(
                            image_bytes
                        )

                    # --------------------------------
                    # 3. BLIP image description
                    # --------------------------------

                    caption = describe_image(
                        image_path
                    )

                    # --------------------------------
                    # 4. CLIP similarity
                    # --------------------------------

                    clip_score = compare_image_with_text(
                        image_path,
                        caption
                    )

                    # --------------------------------
                    # 5. Store image result
                    # --------------------------------

                    results.append(
                        {
                            "content": caption,
                            "source": file_path.name,
                            "file_type": "pdf_image",
                            "page": page_number,
                            "section": section,
                            "slide": None,
                            "sheet": None,
                            "row": None,
                            "image_path": str(image_path),
                            "clip_score": clip_score,
                        }
                    )

                except Exception as error:

                    print(
                        f"Could not process image "
                        f"{image_number} on page "
                        f"{page_number}: {error}"
                    )

    return results