from __future__ import annotations

import hashlib
import hmac

from src.config.settings import HMAC_DIGEST_LENGTH, HMAC_SECRET_KEY, MASK_FORMAT
from src.pii_detection.presidio_detector import Detection


def hash_value(value: str) -> str:
    digest = hmac.new(HMAC_SECRET_KEY, value.strip().encode("utf-8"), hashlib.sha256).hexdigest()
    return digest[:HMAC_DIGEST_LENGTH]


def mask_text(text: str, detections: list[Detection]) -> tuple[str, dict[str, str]]:
    mask_map: dict[str, str] = {}
    masked_text = text

    for detection in sorted(detections, key=lambda item: item.start, reverse=True):
        original = text[detection.start : detection.end]
        if original not in mask_map:
            digest = hash_value(original)
            mask_map[original] = MASK_FORMAT.format(entity=detection.entity_type, digest=digest)
        masked_text = masked_text[: detection.start] + mask_map[original] + masked_text[detection.end :]

    return masked_text, mask_map
