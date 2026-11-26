from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

IMAGE_PATH = Path("images/sample.jpg")
OUTPUT_PATH = Path("outputs/rgb_histogram.png")


def main():
    if not IMAGE_PATH.exists():
        raise FileNotFoundError(
            f"Add your image at {IMAGE_PATH}"
        )

    image = Image.open(IMAGE_PATH).convert("RGB")
    pixels = np.asarray(image)

    print(f"Image size: {image.width} x {image.height}")
    print(f"Array shape: {pixels.shape}")
    print(f"Data type: {pixels.dtype}")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    names = ("Red", "Green", "Blue")
    colors = ("red", "green", "blue")

    plt.figure(figsize=(9, 5))
    for i, (name, color) in enumerate(zip(names, colors)):
        hist, _ = np.histogram(
            pixels[:, :, i], bins=256, range=(0, 256)
        )
        plt.plot(hist, color=color, label=name)

    plt.title("RGB Image Histogram")
    plt.xlabel("Pixel intensity")
    plt.ylabel("Number of pixels")
    plt.xlim(0, 255)
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=150)
    print(f"Saved histogram to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()