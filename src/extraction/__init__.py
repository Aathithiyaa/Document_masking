from __future__ import annotations

from pathlib import Path

from src.extraction.docx_extractor import extract_docx
from src.extraction.excel_extractor import extract_excel
from src.extraction.pdf_extractor import extract_pdf


def extract_text(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return extract_pdf(path)
    if suffix == ".docx":
        return extract_docx(path)
    if suffix in {".xlsx", ".xls", ".csv"}:
        return extract_excel(path)
    if suffix == ".txt":
        return path.read_text(encoding="utf-8")

    raise ValueError(f"Unsupported file type: {suffix}")
