# Ollama Document Reader

A simple local AI document reader built using Python, Streamlit, Ollama, PyMuPDF, and Tesseract OCR.

This project allows users to upload a PDF or image, extract text from it, and ask questions about the document using a locally running Ollama model.

The goal of this project is to create a simple privacy-friendly document understanding assistant that can read PDFs and images without depending on cloud-based AI APIs.

---

## Features

* Upload PDF files
* Upload image files such as PNG, JPG, and JPEG
* Extract text from normal PDFs
* Extract text from images using OCR
* Ask questions about the uploaded document
* Summarize the document
* Explain the document in simple language
* Run locally using Ollama
* Simple Streamlit web interface

---

## Current Project Scope

This is the first version of the project.

The current version supports:

```text
PDF/Image Upload → Text Extraction → Question → Ollama Answer
```

This project does not yet use advanced RAG with vector databases. RAG can be added later after the basic document reader works properly.

---

## Project Structure

```text
Pet_project/
│
├── app.py
├── requirements.txt
├── README.md
│
├── test_pdf.py
├── test_image.py
├── test_ollama.py
│
├── uploads/
│
└── utils/
    ├── __init__.py
    ├── pdf_reader.py
    ├── image_reader.py
    └── ollama_client.py
```

---

## File Explanation

### `app.py`

Main Streamlit application.

It handles:

* File upload
* File type detection
* PDF text extraction
* Image OCR extraction
* User question input
* Ollama response display

---

### `utils/pdf_reader.py`

Extracts text from PDF files using PyMuPDF.

It works best for normal PDFs where text is selectable.

It may not work properly for scanned PDFs because scanned PDFs are usually image-based. OCR support for scanned PDFs can be added later.

---

### `utils/image_reader.py`

Extracts text from images using Tesseract OCR through the `pytesseract` Python package.

It works best for:

* Clear screenshots
* Printed documents
* Scanned notes
* Bills
* Receipts
* Forms

It may not work perfectly for blurry images or handwritten text.

---

### `utils/ollama_client.py`

Connects Python to the local Ollama server.

It sends the extracted document text and user question to the selected Ollama model and returns the generated answer.

---

### `uploads/`

Stores uploaded PDF and image files temporarily.

---

## Requirements

Before running this project, make sure you have:

* Python installed
* Virtual environment created
* Ollama installed
* At least one Ollama model downloaded
* Tesseract OCR installed for image reading

---

## Recommended Python Version

Use Python 3.10 or above.

Recommended:

```text
Python 3.10.11
```

---

## Setup Instructions

### 1. Clone or create the project folder

Create a folder named:

```text
Pet_project
```

Open it in VS Code.

---

### 2. Create virtual environment

In the VS Code terminal, run:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate
```

After activation, the terminal should show:

```text
(.venv)
```

---

### 3. Install Python packages

Make sure `requirements.txt` contains:

```txt
streamlit
pymupdf
requests
pillow
pytesseract
```

Then install:

```powershell
pip install -r requirements.txt
```

---

## Ollama Setup

### 1. Install Ollama

Download and install Ollama from the official Ollama website.

After installation, check if Ollama is working:

```powershell
ollama list
```

---

### 2. Pull a model

Recommended model:

```powershell
ollama pull llama3.1
```

If your laptop is slow, use a smaller model:

```powershell
ollama pull phi3
```

---

### 3. Test Ollama

Run:

```powershell
ollama run llama3.1
```

Ask a simple question like:

```text
Hello, are you working?
```

If it replies, Ollama is working.

---

## Tesseract OCR Setup

Tesseract OCR is required for reading text from images.

The Python package `pytesseract` is only a wrapper. You must also install the actual Tesseract OCR software.

### Windows Setup

Install Tesseract OCR.

In this project, the Tesseract path is set as:

```text
C:\Users\sriram.vishal\Documents\tesseract_ocr\tesseract.exe
```

In `utils/image_reader.py`, the path should be:

```python
TESSERACT_PATH = r"C:\Users\sriram.vishal\Documents\tesseract_ocr\tesseract.exe"
```

If your Tesseract is installed somewhere else, update the path accordingly.

---

## How to Run the App

Start the Streamlit app using:

```powershell
streamlit run app.py
```

A browser window will open.

You can then:

1. Upload a PDF or image.
2. View extracted text.
3. Ask a question.
4. Get an answer from Ollama.

---

## Example Questions

After uploading a document, you can ask:

```text
Summarize this document.
```

```text
What is the main topic of this document?
```

```text
Explain this in simple words.
```

```text
What are the important points?
```

```text
What conclusion can be inferred from this document?
```

```text
What information is present in this image?
```

---

## Testing PDF Extraction

Place a PDF inside the `uploads` folder.

Example:

```text
uploads/sample.pdf
```

Run:

```powershell
python test_pdf.py
```

Expected output:

```text
Extracted PDF text will be printed in the terminal.
```

---

## Testing Image OCR

Place an image inside the `uploads` folder.

Example:

```text
uploads/mermaid-diagram.png
```

Run:

```powershell
python test_image.py
```

Expected output:

```text
Extracted image text will be printed in the terminal.
```

---

## Testing Ollama With PDF

Place a PDF inside the `uploads` folder.

Example:

```text
uploads/sample.pdf
```

Run:

```powershell
python test_ollama.py
```

Expected output:

```text
Ollama will summarize or answer a question from the PDF.
```

---

## Current Flow

```text
User uploads file
        ↓
System checks file type
        ↓
PDF text extraction OR image OCR
        ↓
Extracted text is shown
        ↓
User asks a question
        ↓
Text + question is sent to Ollama
        ↓
Ollama returns answer
```

---

## Limitations

This is a simple first version.

Current limitations:

* Large PDFs may be slow
* Very large document text may exceed the model context limit
* Scanned PDFs are not fully supported yet
* OCR accuracy depends on image quality
* Handwritten text may not be extracted properly
* No vector database is used yet
* No document chunking is used yet
* No source citation is shown yet

---

## Future Improvements

The next upgrades can be:

### 1. Add Simple RAG

Split document text into chunks and retrieve only relevant chunks before sending to Ollama.

Possible tools:

```text
ChromaDB
FAISS
Ollama embeddings
```

---

### 2. Add Scanned PDF Support

Convert PDF pages into images and apply OCR to each page.

---

### 3. Add Multiple Document Support

Allow users to upload multiple PDFs or images and ask questions across all documents.

---

### 4. Add Source References

Show which page or section was used to answer the question.

---

### 5. Add Export Feature

Allow users to export summaries or answers as:

```text
TXT
PDF
DOCX
```

---

## Recommended Development Order

Follow this order:

```text
1. PDF text extraction
2. Ollama question answering
3. Streamlit UI
4. Image OCR
5. PDF + image support in same app
6. Chunking
7. Simple RAG
8. Source references
9. Multiple file support
```

---

## Project Summary

This project is a local AI-powered document reader that can read PDFs and images, extract text, and answer questions using Ollama.

It is simple, practical, and a good beginner-friendly project for learning:

* Local LLMs
* Ollama
* OCR
* PDF processing
* Streamlit apps
* Document question answering
* Basic RAG concepts

The current version focuses on making the system work end-to-end before adding advanced RAG.
