from PIL import Image
import pytesseract
import os


TESSERACT_PATH = r"C:\Users\sriram.vishal\Documents\tesseract_ocr\tesseract.exe"

if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
else:
    print(f"Tesseract not found at: {TESSERACT_PATH}")


def extract_text_from_image(image_path: str) -> str:
    """
    Extract text from image files using OCR.
    Works best for clear printed text.
    """

    try:
        if not os.path.exists(image_path):
            return f"Image file not found: {image_path}"

        image = Image.open(image_path)

        text = pytesseract.image_to_string(image)

        if not text.strip():
            return "No readable text found in this image."

        return text.strip()

    except Exception as e:
        return f"Error reading image: {str(e)}"