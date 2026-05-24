from __future__ import annotations

from pathlib import Path

import pandas as pd


def extract_excel(path: Path) -> str:
    if path.suffix.lower() == ".csv":
        frames = {"Sheet1": pd.read_csv(path, dtype=str)}
    else:
        frames = pd.read_excel(path, sheet_name=None, dtype=str)

    chunks: list[str] = []
    for sheet_name, frame in frames.items():
        cleaned = frame.fillna("")
        chunks.append(f"Sheet: {sheet_name}")
        chunks.append(cleaned.to_csv(index=False))

    return "\n".join(chunks)
