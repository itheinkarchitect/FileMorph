from docx import Document
from pathlib import Path

def txt_to_docx(input_file_path: Path, output_file_path: Path):
    doc = Document()

    with open(input_file_path, 'r', encoding='utf-8') as txt_file:
        for line in txt_file:
            doc.add_paragraph(line.rstrip('\n'))

    doc.save(output_file_path)