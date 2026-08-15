from PIL import Image
from transformers import CLIPProcessor, CLIPModel


# Load CLIP model
processor = CLIPProcessor.from_pretrained(
    "openai/clip-vit-base-patch32"
)

model = CLIPModel.from_pretrained(
    "openai/clip-vit-base-patch32"
)


def compare_image_with_text(image_path, text):
    """
    Compare an image with text using CLIP.
    """

    image = Image.open(image_path).convert("RGB")

    inputs = processor(
        text=[text],
        images=image,
        return_tensors="pt",
        padding=True
    )

    outputs = model(**inputs)

    score = outputs.logits_per_image.item()

    return score


if __name__ == "__main__":

    image_path = input("Enter image path: ").strip().strip('"')

    text = input("Enter text to compare: ").strip()

    try:
        score = compare_image_with_text(
            image_path,
            text
        )

        print("\n==============================")
        print("CLIP SIMILARITY SCORE")
        print("==============================")
        print(score)

    except Exception as error:
        print("\nERROR!")
        print(error)