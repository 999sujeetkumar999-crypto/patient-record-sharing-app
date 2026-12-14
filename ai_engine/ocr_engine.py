import fitz
from PIL import Image
import pytesseract

def extract_pdf_text(file_path):

    document = fitz.open(file_path)
    extracted_text = ""

    for page in document:
        extracted_text += page.get_text()

    document.close()
    return extracted_text

def extract_image_text(file_path):
    image = Image.open(file_path)
    extracted_text = pytesseract.iamge_to_string(image)

    return extracted_text