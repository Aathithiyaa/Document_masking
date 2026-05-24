from __future__ import annotations

from datetime import datetime


def generate_report(masked_text: str) -> str:
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"""SECURE MASKED REPORT
--------------------
Generated At: {generated_at}

{masked_text}
"""
