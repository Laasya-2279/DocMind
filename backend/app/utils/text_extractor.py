from pypdf import PdfReader
#V1 for pdfs only
def extract_text_from_pdf(file_path: str) -> str:
    """
    Extracts text from a PDF file page by page.

    Args:
        file_path (str): Path to the PDF file

    Returns:
        str: Extracted text from the PDF
    """
    reader = PdfReader(file_path)
    full_text = ""

    for page_number, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            full_text += f"\n--- Page {page_number + 1} ---\n"
            full_text += text

    return full_text.strip()
