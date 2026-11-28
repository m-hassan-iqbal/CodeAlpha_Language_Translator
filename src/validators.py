"""Input validation logic."""

from typing import Optional
from src.config import SUPPORTED_LANGUAGES, SUPPORTED_TONES


class ValidationError(Exception):
    """Raised when user input violates validation constraints."""
    pass


def validate_input_text(text: Optional[str], max_length: int = 5000) -> str:
    """Validate source text: check emptiness and length limits."""
    if text is None:
        raise ValidationError("Input text cannot be empty.")

    cleaned = text.strip()
    if not cleaned:
        raise ValidationError("Input text cannot be empty or only whitespace.")

    if len(text) > max_length:
        raise ValidationError(
            f"Input exceeds maximum allowed length of {max_length} characters (current: {len(text)})."
        )

    return cleaned


def validate_target_language(target_lang_code: str) -> str:
    """Validate target language code."""
    valid_codes = [c for c in SUPPORTED_LANGUAGES.keys() if c != "auto"]
    if target_lang_code not in valid_codes:
        raise ValidationError(
            f"Unsupported target language '{target_lang_code}'. Supported: {', '.join(valid_codes)}"
        )
    return target_lang_code


def validate_tone(tone: str) -> str:
    """Validate requested tone."""
    if tone not in SUPPORTED_TONES:
        raise ValidationError(
            f"Unsupported tone '{tone}'. Choose from: {', '.join(SUPPORTED_TONES)}"
        )
    return tone
