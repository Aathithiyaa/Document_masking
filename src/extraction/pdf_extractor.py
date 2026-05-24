from __future__ import annotations

from pathlib import Path


def extract_pdf(path: Path) -> str:
    try:
        import fitz

        with fitz.open(path) as document:
            return "\n".join(page.get_text("text") for page in document)
    except ImportError:
        import pdfplumber

        with pdfplumber.open(path) as pdf:
            return "\n".join(page.extract_text() or "" for page in pdf.pages)
