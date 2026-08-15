from pathlib import Path
from pptx import Presentation

from .image_processor import describe_image
from .clip_processor import compare_image_with_text


def process_pptx(file_path):
    """
    Extract text and images from a PPTX.

    Text is extracted slide by slide.
    Images are sent to BLIP for description.
    CLIP calculates image-text similarity.
    """

    file_path = Path(file_path)

    results = []

    presentation = Presentation(file_path)

    for slide_number, slide in enumerate(
        presentation.slides,
        start=1
    ):

        # -----------------------------
        # 1. Extract text
        # -----------------------------

        text_parts = []

        for shape in slide.shapes:

            if hasattr(shape, "text"):

                text = shape.text.strip()

                if text:
                    text_parts.append(text)

        content = "\n".join(text_parts).strip()

        if content:

            results.append(
                {
                    "content": content,
                    "source": file_path.name,
                    "file_type": "pptx",
                    "page": None,
                    "section": None,
                    "slide": slide_number,
                    "sheet": None,
                    "row": None,
                }
            )

        # -----------------------------
        # 2. Extract images
        # -----------------------------

        image_number = 0

        for shape in slide.shapes:

            if not shape.shape_type == 13:
                continue

            try:

                image_number += 1

                image = shape.image

                image_bytes = image.blob
                image_extension = image.ext

                image_path = (
                    file_path.parent
                    / f"{file_path.stem}_slide_{slide_number}_image_{image_number}.{image_extension}"
                )

                with open(
                    image_path,
                    "wb"
                ) as image_file:

                    image_file.write(
                        image_bytes
                    )

                # -----------------------------
                # 3. BLIP description
                # -----------------------------

                caption = describe_image(
                    image_path
                )

                # -----------------------------
                # 4. CLIP score
                # -----------------------------

                clip_score = compare_image_with_text(
                    image_path,
                    caption
                )

                # -----------------------------
                # 5. Store result
                # -----------------------------

                results.append(
                    {
                        "content": caption,
                        "source": file_path.name,
                        "file_type": "pptx_image",
                        "page": None,
                        "section": None,
                        "slide": slide_number,
                        "sheet": None,
                        "row": None,
                        "image_path": str(image_path),
                        "clip_score": clip_score,
                    }
                )

            except Exception as error:

                print(
                    f"Could not process image "
                    f"{image_number} on slide "
                    f"{slide_number}: {error}"
                )

    return results


if __name__ == "__main__":

    file_path = input(
        "Enter PPTX path: "
    ).strip().strip('"')

    try:

        results = process_pptx(file_path)

        for result in results:

            print("\n==============================")
            print(result)

    except Exception as error:

        print("\nERROR!")
        print(error)