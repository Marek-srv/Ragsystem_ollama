import os
import streamlit as st

from utils.pdf_reader import extract_text_from_pdf
from utils.image_reader import extract_text_from_image
from utils.ollama_client import ask_ollama


UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


st.set_page_config(
    page_title="Ollama Document Reader",
    page_icon="📄",
    layout="wide"
)


st.title("📄 Ollama Document Reader")
st.write("Upload a PDF or image, ask a question, and get an answer using Ollama.")


uploaded_file = st.file_uploader(
    "Upload a PDF or image file",
    type=["pdf", "png", "jpg", "jpeg"]
)


if uploaded_file is not None:
    file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(f"Uploaded: {uploaded_file.name}")

    file_extension = uploaded_file.name.split(".")[-1].lower()

    with st.spinner("Extracting text..."):
        if file_extension == "pdf":
            document_text = extract_text_from_pdf(file_path)
        elif file_extension in ["png", "jpg", "jpeg"]:
            document_text = extract_text_from_image(file_path)
        else:
            document_text = "Unsupported file type."

    if (
        document_text.startswith("Error")
        or document_text.startswith("No readable")
        or document_text.startswith("Unsupported")
    ):
        st.error(document_text)
    else:
        st.subheader("Extracted Text Preview")

        with st.expander("Show extracted text"):
            st.text_area(
                "Document Text",
                document_text[:5000],
                height=300
            )

        st.subheader("Ask a Question")

        question = st.text_input(
            "Enter your question about the document",
            placeholder="Example: Summarize this document in simple words"
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            summarize_btn = st.button("Summarize")

        with col2:
            explain_btn = st.button("Explain Simply")

        with col3:
            ask_btn = st.button("Ask Question")

        final_question = None

        if summarize_btn:
            final_question = "Summarize this document in simple words."

        if explain_btn:
            final_question = "Explain this document in simple and clear language."

        if ask_btn:
            if question.strip():
                final_question = question
            else:
                st.warning("Please enter a question.")

        if final_question:
            with st.spinner("Ollama is reading the document..."):
                answer = ask_ollama(document_text, final_question)

            st.subheader("Answer")
            st.write(answer)

else:
    st.info("Upload a PDF or image file to begin.")