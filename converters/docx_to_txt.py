from docx import Document
from pathlib import Path

def docx_to_txt(input_file_path: Path, output_file_path: Path):
    doc = Document(input_file_path)
    with open(output_file_path, 'w', encoding='utf-8') as txt_file:
        for paragraph in doc.paragraphs:
            txt_file.write(paragraph.text + '\n')