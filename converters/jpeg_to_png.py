from PIL import Image
from pathlib import Path

def jpeg_to_png(input_file: Path, output_file: Path):
    with Image.open(input_file) as img:
        img.save(output_file, "PNG")