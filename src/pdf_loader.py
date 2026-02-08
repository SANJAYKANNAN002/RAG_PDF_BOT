from pypdf import PdfReader

def load_pdf_text(path: str) -> str:
    """
    Load text from a PDF file.

    Args:
        path: Path to PDF file.

    Returns:
        Extracted text as a single string.
    """
    reader = PdfReader(path)

    full_text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            full_text += page_text + "\n"

    return full_text

