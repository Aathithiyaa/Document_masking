from __future__ import annotations


WHITELIST_VALUES = {
    "BANK TRANSACTION REPORT",
    "SECURE MASKED REPORT",
    "INR",
}


def is_whitelisted(value: str) -> bool:
    return value.strip().upper() in WHITELIST_VALUES
