from PIL import Image
from pathlib import Path

def png_to_jpeg(input_file: Path, output_file: Path):
    with Image.open(input_file) as img:
        rgb_image = img.convert("RGB")
        rgb_image.save(output_file, "JPEG")