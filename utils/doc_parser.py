import io
import os
from typing import Tuple
from pypdf import PdfReader

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extracts text from PDF file bytes using pypdf.
    """
    try:
        pdf_file = io.BytesIO(file_bytes)
        reader = PdfReader(pdf_file)
        pages_text = []
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                pages_text.append(page_text.strip())
        return "\n\n".join(pages_text)
    except Exception as e:
        raise RuntimeError(f"Failed to parse PDF document: {str(e)}")

def extract_text_from_file(file_name: str, file_bytes: bytes) -> str:
    """
    Identifies the file type by its extension and returns extracted text.
    Supports .txt, .md, and .pdf files.
    """
    _, ext = os.path.splitext(file_name.lower())

    if ext == ".pdf":
        return extract_text_from_pdf(file_bytes)
    elif ext in [".txt", ".md"]:
        # Try decoding with UTF-8, fallback to latin-1 if needed
        try:
            return file_bytes.decode("utf-8")
        except UnicodeDecodeError:
            return file_bytes.decode("latin-1", errors="replace")
    else:
        raise ValueError(f"Unsupported file format: {ext}. Only PDF, TXT, and MD are supported.")

def get_file_metadata(file_name: str, file_bytes: bytes) -> Tuple[str, float]:
    """
    Utility helper to calculate file display size in KB and format names.
    """
    size_kb = len(file_bytes) / 1024.0
    return file_name, round(size_kb, 2)
