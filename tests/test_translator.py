"""Unit tests for Translator facade and AI service mocking."""

import pytest
from unittest.mock import MagicMock
from src.config import AppConfig
from src.ai_service import AIService, AIServiceError, MissingCredentialsError
from src.translator import Translator, is_rtl_language
from src.validators import ValidationError


@pytest.fixture
def mock_config():
    """Provide a test AppConfig."""
    return AppConfig(
        api_key="test-mock-api-key",
        model="gpt-4o-mini",
        max_input_length=5000,
        timeout_seconds=15,
    )


def test_is_rtl_language():
    """Test right-to-left detection."""
    assert is_rtl_language("ur") is True
    assert is_rtl_language("ar") is True
    assert is_rtl_language("en") is False
    assert is_rtl_language("es") is False


def test_translator_missing_api_key():
    """Test translator raises MissingCredentialsError when api_key is empty."""
    config = AppConfig(api_key="")
    translator = Translator(config)
    with pytest.raises(MissingCredentialsError, match="API key not found"):
        translator.translate("Hello world", "ur", "Professional")


def test_translator_success_mocked(mock_config):
    """Test successful translation execution with mocked AI service."""
    mock_ai = MagicMock(spec=AIService)
    mock_ai.generate_chat_completion.return_value = "میں آپ کے ساتھ کام کرنے کا منتظر ہوں۔"

    translator = Translator(config=mock_config, ai_service=mock_ai)
    output = translator.translate(
        text="I am looking forward to working with you.",
        target_lang_code="ur",
        tone="Professional",
    )

    assert output.translated_text == "میں آپ کے ساتھ کام کرنے کا منتظر ہوں۔"
    assert output.target_language_code == "ur"
    assert output.target_language_name == "Urdu"
    assert output.tone == "Professional"
    assert output.is_rtl is True
    assert output.detected_source.code == "en"

    # Verify AI service was called with proper messages
    mock_ai.generate_chat_completion.assert_called_once()
    call_args = mock_ai.generate_chat_completion.call_args[1]
    assert "Urdu" in call_args["user_message"]
    assert "Professional" in call_args["user_message"]
    assert "I am looking forward to working with you." in call_args["user_message"]


def test_translator_validation_failure(mock_config):
    """Test that validation errors are raised before AI service is called."""
    mock_ai = MagicMock(spec=AIService)
    translator = Translator(config=mock_config, ai_service=mock_ai)

    with pytest.raises(ValidationError):
        translator.translate("", "ur", "Professional")

    mock_ai.generate_chat_completion.assert_not_called()


def test_ai_service_error_propagation(mock_config):
    """Test that AIServiceError propagates properly through translator."""
    mock_ai = MagicMock(spec=AIService)
    mock_ai.generate_chat_completion.side_effect = AIServiceError("Network timeout connecting to provider.")

    translator = Translator(config=mock_config, ai_service=mock_ai)

    with pytest.raises(AIServiceError, match="Network timeout"):
        translator.translate("Hello", "es", "Casual")
