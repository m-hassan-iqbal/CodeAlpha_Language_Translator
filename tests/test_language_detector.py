"""Unit tests for language detector."""

from src.language_detector import detect_language


def test_detect_language_english():
    """Test English sentence detection."""
    result = detect_language("I am looking forward to working with you.")
    assert result.code == "en"
    assert result.name == "English"
    assert result.is_supported is True


def test_detect_language_urdu():
    """Test Urdu sentence detection."""
    result = detect_language("میں آپ کے ساتھ کام کرنے کا منتظر ہوں۔")
    assert result.code == "ur"
    assert result.name == "Urdu"
    assert result.is_supported is True


def test_detect_language_spanish():
    """Test Spanish sentence detection."""
    result = detect_language("Es un placer conocerte y colaborar juntos.")
    assert result.code == "es"
    assert result.name == "Spanish"
    assert result.is_supported is True


def test_detect_language_empty():
    """Test empty input handling in detector."""
    result = detect_language("")
    assert result.code == "unknown"
    assert result.is_supported is False
