import pymupdf
from pathlib import Path

def pdf_to_docx(input_pdf_path: Path, output_docx_path: Path):
    doc = pymupdf.open(input_pdf_path)
    doc.save(output_docx_path, garbage=4, deflate=True, clean=True)
    doc.close()