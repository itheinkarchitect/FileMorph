from docx import Document
from reportlab.pdfgen import canvas
from pathlib import Path


def docx_to_pdf(input_file: Path, output_file: Path):
    doc = Document(input_file)

    c = canvas.Canvas(str(output_file))
    c.setFont("Helvetica", 12)

    y_position = 800

    for paragraph in doc.paragraphs:
        c.drawString(100, y_position, paragraph.text)
        y_position -= 15

        if y_position < 50:
            c.showPage()
            c.setFont("Helvetica", 12)
            y_position = 800

    c.save()