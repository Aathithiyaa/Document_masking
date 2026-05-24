from __future__ import annotations

import re


REGEX_PATTERNS: dict[str, re.Pattern[str]] = {
    "EMAIL": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "PHONE_NUMBER": re.compile(r"(?<!\d)(?:\+91[-\s]?)?[6-9]\d{9}(?!\d)"),
    "ACCOUNT_NUMBER": re.compile(r"(?i)(?<=account\s)(?:number\s*[:\-]?\s*)?\d{9,18}\b|\b\d{11,18}\b"),
    "IFSC_CODE": re.compile(r"\b[A-Z]{4}0[A-Z0-9]{6}\b"),
    "CLIENT_ID": re.compile(r"(?i)(?<=client id:\s)[A-Za-z0-9_-]{6,32}\b"),
    "TRANSACTION_ID": re.compile(r"(?i)\b(?:TXN|UTR|IMPS|NEFT|RTGS)[A-Z0-9]{5,30}\b"),
    "AMOUNT": re.compile(r"(?i)(?<=\bINR\s)\d+(?:,\d{2,3})*(?:\.\d{1,2})?\b"),
}

LABELED_VALUE_PATTERNS: dict[str, re.Pattern[str]] = {
    "CUSTOMER_NAME": re.compile(r"(?im)(Customer Name\s*:\s*)([A-Z][A-Z .'-]{2,80})$"),
    "CLIENT_ID": re.compile(r"(?im)(Client ID\s*:\s*)([A-Za-z0-9_-]{6,32})$"),
    "ACCOUNT_NUMBER": re.compile(r"(?im)(Account Number\s*:\s*)(\d{9,18})$"),
    "IFSC_CODE": re.compile(r"(?im)(IFSC Code\s*:\s*)([A-Z]{4}0[A-Z0-9]{6})$"),
    "TRANSACTION_ID": re.compile(r"(?im)(Transaction ID\s*:\s*)([A-Za-z0-9_-]{6,40})$"),
}
