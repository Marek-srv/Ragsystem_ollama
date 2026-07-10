import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract text from a normal text-based PDF.
    This will work for PDFs that have selectable text.
    """

    text = ""

    try:
        doc = fitz.open(pdf_path)

        for page_number, page in enumerate(doc, start=1):
            page_text = page.get_text()

            if page_text.strip():
                text += f"\n\n--- Page {page_number} ---\n"
                text += page_text

        doc.close()

        if not text.strip():
            return "No readable text found in this PDF. It may be a scanned PDF."

        return text.strip()

    except Exception as e:
        return f"Error reading PDF: {str(e)}"