import pymupdf
from pathlib import Path

def pdf_to_txt(input_file: Path, output_file: Path):
    pdf_document = pymupdf.open(input_file)

    with open(output_file, 'w', encoding='utf-8') as txt_file:
        for page_number in range(len(pdf_document)):
            page = pdf_document[page_number]
            text = page.get_text()
            txt_file.write(text)
            txt_file.write("\n\n")

    pdf_document.close()