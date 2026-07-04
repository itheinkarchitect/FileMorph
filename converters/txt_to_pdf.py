from reportlab.pdfgen import canvas

from pathlib import Path

def txt_to_pdf(input_file: Path, output_file: Path):
    with open(input_file, 'r', encoding='utf-8') as txt_file:
        text = txt_file.read()

    c = canvas.Canvas(str(output_file)) #создаем объект Canvas для создания PDF
    c.setFont("Helvetica", 12)

    lines = text.splitlines()
    y_position = 800
    for line in lines:
        c.drawString(100, y_position, line)
        y_position -= 15 

    c.save()