from __future__ import annotations

import os


HMAC_SECRET_KEY = os.getenv("HMAC_SECRET_KEY", "change-this-local-secret").encode("utf-8")
HMAC_DIGEST_LENGTH = int(os.getenv("HMAC_DIGEST_LENGTH", "16"))
MASK_FORMAT = os.getenv("MASK_FORMAT", "[{entity}:{digest}]")

PRESIDIO_LANGUAGE = os.getenv("PRESIDIO_LANGUAGE", "en")
ENABLE_PRESIDIO = os.getenv("ENABLE_PRESIDIO", "1") == "1"
PRESIDIO_ENTITIES = [
    entity.strip()
    for entity in os.getenv("PRESIDIO_ENTITIES", "PERSON,EMAIL_ADDRESS,PHONE_NUMBER").split(",")
    if entity.strip()
]
