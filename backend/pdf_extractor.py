import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path):
    """
    Extract text from each page of the PDF
    """

    document = fitz.open(pdf_path)

    full_text = ""

    for page in document:
        text = page.get_text()
        full_text += text

    return full_text