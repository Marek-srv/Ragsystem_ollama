from utils.pdf_reader import extract_text_from_pdf

pdf_path = "uploads/sample.pdf"

text = extract_text_from_pdf(pdf_path)

print(text[:2000])