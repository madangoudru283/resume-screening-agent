import os
from PyPDF2 import PdfReader

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts all text content from a given PDF file.
    
    Args:
        pdf_path (str): Absolute or relative path to the PDF file.
        
    Returns:
        str: Extracted raw text from the PDF.
        
    Raises:
        FileNotFoundError: If the file does not exist.
        RuntimeError: For errors during reading or parsing.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found at: {pdf_path}")
        
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page_idx, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    except Exception as e:
        raise RuntimeError(f"Error parsing PDF file {pdf_path}: {e}")
        
    return text.strip()
