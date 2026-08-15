from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration


# Load BLIP model
processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)


def describe_image(image_path):
    """
    Generate a description of an image using BLIP.
    """

    image = Image.open(image_path).convert("RGB")

    inputs = processor(
        images=image,
        return_tensors="pt"
    )

    output = model.generate(
        **inputs,
        max_new_tokens=100
    )

    description = processor.decode(
        output[0],
        skip_special_tokens=True
    )

    return description


if __name__ == "__main__":
    image_path = input("Enter image path: ").strip().strip('"')

    try:
        description = describe_image(image_path)

        print("\n==============================")
        print("IMAGE DESCRIPTION")
        print("==============================")
        print(description)

    except Exception as error:
        print("\nERROR!")
        print(error)