"""Automatic language detection module."""

from dataclasses import dataclass
from typing import Optional
import langdetect
from langdetect import DetectorFactory
from src.config import SUPPORTED_LANGUAGES

# Enforce deterministic detection results
DetectorFactory.seed = 0


@dataclass
class DetectionResult:
    """Represents a language detection outcome."""
    code: str
    name: str
    is_supported: bool
    confidence: Optional[float] = None


def detect_language(text: str) -> DetectionResult:
    """
    Detect language of input text using local heuristic detection.
    Falls back gracefully if short or ambiguous.
    """
    cleaned = text.strip()
    if not cleaned:
        return DetectionResult(code="unknown", name="Unknown", is_supported=False)

    try:
        detected_code = langdetect.detect(cleaned)
        name = SUPPORTED_LANGUAGES.get(detected_code, detected_code.upper())
        is_supported = detected_code in SUPPORTED_LANGUAGES

        return DetectionResult(
            code=detected_code,
            name=name,
            is_supported=is_supported,
            confidence=0.9,
        )
    except Exception:
        return DetectionResult(
            code="unknown",
            name="Unknown / Ambiguous",
            is_supported=False,
            confidence=0.0,
        )
