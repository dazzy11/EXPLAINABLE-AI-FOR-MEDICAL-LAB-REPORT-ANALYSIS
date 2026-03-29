import pytesseract
from pdf2image import convert_from_bytes

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

async def extract_text(file):

    pdf_bytes = await file.read()

    images = convert_from_bytes(pdf_bytes)

    text = ""

    for img in images:
        text += pytesseract.image_to_string(img)

    return text