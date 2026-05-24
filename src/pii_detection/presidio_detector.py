from __future__ import annotations

from dataclasses import dataclass

from src.config.settings import ENABLE_PRESIDIO, PRESIDIO_ENTITIES, PRESIDIO_LANGUAGE
from src.pii_detection.regex_patterns import LABELED_VALUE_PATTERNS, REGEX_PATTERNS
from src.pii_detection.whitelist import is_whitelisted
from src.utils.logger import get_logger


logger = get_logger(__name__)


@dataclass(frozen=True)
class Detection:
    start: int
    end: int
    entity_type: str
    score: float
    source: str


def _detect_with_regex(text: str) -> list[Detection]:
    detections: list[Detection] = []
    known_values: set[tuple[str, str]] = set()

    for entity_type, pattern in LABELED_VALUE_PATTERNS.items():
        for match in pattern.finditer(text):
            value = match.group(2).strip()
            if is_whitelisted(value):
                continue
            start, end = match.span(2)
            detections.append(Detection(start, end, entity_type, 0.95, "regex-label"))
            known_values.add((entity_type, value))

    for entity_type, value in known_values:
        search_from = 0
        while True:
            start = text.find(value, search_from)
            if start == -1:
                break
            detections.append(
                Detection(start, start + len(value), entity_type, 0.90, "regex-repeat")
            )
            search_from = start + len(value)

    for entity_type, pattern in REGEX_PATTERNS.items():
        for match in pattern.finditer(text):
            value = match.group(0).strip()
            if is_whitelisted(value):
                continue
            detections.append(
                Detection(match.start(), match.end(), entity_type, 0.90, "regex")
            )

    return detections


def _detect_with_presidio(text: str) -> list[Detection]:
    if not ENABLE_PRESIDIO:
        return []

    try:
        from presidio_analyzer import AnalyzerEngine

        analyzer = AnalyzerEngine()
        results = analyzer.analyze(
            text=text,
            language=PRESIDIO_LANGUAGE,
            entities=PRESIDIO_ENTITIES,
        )
    except Exception as exc:
        logger.warning("Presidio detection skipped: %s", exc)
        return []

    detections: list[Detection] = []
    for result in results:
        value = text[result.start : result.end]
        if is_whitelisted(value):
            continue
        detections.append(
            Detection(
                result.start,
                result.end,
                result.entity_type,
                result.score,
                "presidio",
            )
        )
    return detections


def _merge_detections(detections: list[Detection]) -> list[Detection]:
    ordered = sorted(detections, key=lambda item: (item.start, -(item.end - item.start), -item.score))
    merged: list[Detection] = []

    for detection in ordered:
        if detection.start >= detection.end:
            continue
        if not merged or detection.start >= merged[-1].end:
            merged.append(detection)
            continue

        previous = merged[-1]
        previous_len = previous.end - previous.start
        current_len = detection.end - detection.start
        if current_len > previous_len or detection.score > previous.score:
            merged[-1] = detection

    return merged


def detect_pii(text: str) -> list[Detection]:
    detections = _detect_with_regex(text) + _detect_with_presidio(text)
    return _merge_detections(detections)
