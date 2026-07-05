from reportlab.pdfgen import canvas
from pathlib import Path

def jpeg_to_pdf(input_file: Path, output_file: Path):
    c = canvas.Canvas(str(output_file))
    c.drawImage(str(input_file), 0, 0, width=c._pagesize[0], height=c._pagesize[1])
    c.showPage()
    c.save()