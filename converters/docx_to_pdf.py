from docx import Document
from pathlib import Path
from docx import FPDF

def docx_to_pdf(input_file: Path, output_file: Path):
    doc = Document(input_file)

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    for para in doc.paragraphs:
        pdf.set_font("Arial", size=12)
        pdf.multi_cell(0, 10, para.text)

    pdf.output(output_file)