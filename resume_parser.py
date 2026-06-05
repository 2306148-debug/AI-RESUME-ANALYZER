import pdfplumber
import docx
from PIL import Image
import pytesseract

# ⚠️ Set this if needed (Windows)
#pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text(file, file_type):
    text = ""

    if file_type == "pdf":
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

    elif file_type == "docx":
        doc = docx.Document(file)
        for para in doc.paragraphs:
            text += para.text + "\n"

    elif file_type == "image":
        image = Image.open(file)
        text = pytesseract.image_to_string(image)

    return text.lower()


def extract_skills(text):
    # simple keyword-based extraction
    SKILLS = [
        "python","ml","machine learning","deep learning","tensorflow",
        "pandas","numpy","statistics","sql","excel",
        "html","css","javascript","react","node",
        "java","c++","communication","data analysis"
    ]

    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return list(set(found))