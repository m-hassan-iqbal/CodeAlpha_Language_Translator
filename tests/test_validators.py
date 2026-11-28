"""Unit tests for input validators."""

import pytest
from src.validators import (
    validate_input_text,
    validate_target_language,
    validate_tone,
    ValidationError,
)


def test_validate_input_text_valid():
    """Test valid input string passes and trims whitespace."""
    text = "   Hello world!   "
    assert validate_input_text(text) == "Hello world!"


def test_validate_input_text_empty():
    """Test empty string raises ValidationError."""
    with pytest.raises(ValidationError, match="cannot be empty"):
        validate_input_text("")


def test_validate_input_text_whitespace():
    """Test whitespace-only string raises ValidationError."""
    with pytest.raises(ValidationError, match="cannot be empty or only whitespace"):
        validate_input_text("   \n\t  ")


def test_validate_input_text_none():
    """Test None raises ValidationError."""
    with pytest.raises(ValidationError, match="cannot be empty"):
        validate_input_text(None)


def test_validate_input_text_exceeds_max_length():
    """Test string exceeding max length raises ValidationError."""
    long_text = "a" * 5001
    with pytest.raises(ValidationError, match="exceeds maximum allowed length"):
        validate_input_text(long_text, max_length=5000)


def test_validate_target_language_valid():
    """Test valid target language code passes."""
    assert validate_target_language("ur") == "ur"
    assert validate_target_language("es") == "es"


def test_validate_target_language_invalid():
    """Test invalid target language code raises ValidationError."""
    with pytest.raises(ValidationError, match="Unsupported target language"):
        validate_target_language("xyz")


def test_validate_target_language_auto_forbidden():
    """Test 'auto' is forbidden as target language."""
    with pytest.raises(ValidationError, match="Unsupported target language"):
        validate_target_language("auto")


def test_validate_tone_valid():
    """Test valid tones pass."""
    assert validate_tone("Professional") == "Professional"
    assert validate_tone("Formal") == "Formal"
    assert validate_tone("Casual") == "Casual"


def test_validate_tone_invalid():
    """Test invalid tone raises ValidationError."""
    with pytest.raises(ValidationError, match="Unsupported tone"):
        validate_tone("Sarcastic")
