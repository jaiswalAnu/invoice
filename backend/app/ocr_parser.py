import pytesseract
from PIL import Image
import re
from pdf2image import convert_from_path

def ocr_text_from_file(file_path):
    if file_path.endswith(".pdf"):
        images = convert_from_path(file_path)
        text = ""
        for img in images:
            text += pytesseract.image_to_string(img)
        return text
    else:
        img = Image.open(file_path)
        return pytesseract.image_to_string(img)

def extract_invoice_data(file_path):
    raw_text = ocr_text_from_file(file_path)
    data = {
        "invoice_number": re.search(r"Invoice\s*#?:?\s*(\S+)", raw_text, re.I),
        "date": re.search(r"(Date|Dated)[:\s]*([0-9]{2,4}[\/\-\.][0-9]{1,2}[\/\-\.][0-9]{1,4})", raw_text),
        "vendor": re.search(r"(From|Vendor)[:\s]*(.+)", raw_text),
        "total": re.search(r"Total\s*Amount[:\s]*\$?([\d,]+\.\d{2})", raw_text)
    }

    extracted = {}
    for key, match in data.items():
        extracted[key] = match.group(1) if match else "Not Found"
    return extracted
