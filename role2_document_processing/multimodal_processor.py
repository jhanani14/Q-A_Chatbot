from .image_processor import describe_image
from .clip_processor import compare_image_with_text


def process_multimodal(image_path, text):
    """
    Generate an image description using BLIP
    and compare the image with text using CLIP.
    """

    # Step 1: BLIP describes the image
    image_description = describe_image(image_path)

    # Step 2: CLIP compares image and text
    similarity_score = compare_image_with_text(image_path, text)

    return {
        "image_description": image_description,
        "comparison_text": text,
        "similarity_score": similarity_score
    }


if __name__ == "__main__":

    image_path = input("Enter image path: ").strip().strip('"')
    text = input("Enter text to compare: ").strip()

    try:
        result = process_multimodal(image_path, text)

        print("\n==============================")
        print("MULTIMODAL RESULT")
        print("==============================")

        print("Image Description:")
        print(result["image_description"])

        print("\nText:")
        print(result["comparison_text"])

        print("\nCLIP Similarity Score:")
        print(result["similarity_score"])

    except Exception as error:
        print("\nERROR!")
        print(error)