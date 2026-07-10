from utils.pdf_reader import extract_text_from_pdf
from utils.ollama_client import ask_ollama


pdf_path = "uploads/sample.pdf"

document_text = extract_text_from_pdf(pdf_path)

question = "Summarize this document in simple words."

answer = ask_ollama(document_text, question)

print("\nOLLAMA ANSWER:\n")
print(answer)