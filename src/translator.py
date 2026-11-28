"""Main translation facade orchestrator."""

from dataclasses import dataclass
from typing import Optional
from src.config import AppConfig, SUPPORTED_LANGUAGES
from src.validators import validate_input_text, validate_target_language, validate_tone
from src.language_detector import detect_language, DetectionResult
from src.prompts import build_translation_prompt
from src.ai_service import AIService, AIServiceError, MissingCredentialsError


@dataclass
class TranslationOutput:
    """Structured translation output."""
    original_text: str
    translated_text: str
    target_language_code: str
    target_language_name: str
    detected_source: DetectionResult
    tone: str
    is_rtl: bool


def is_rtl_language(language_code: str) -> bool:
    """Check if the given language code corresponds to a right-to-left script."""
    return language_code.lower() in {"ur", "ar", "he", "fa", "ps", "sd"}


class Translator:
    """High-level facade orchestrating translation workflows."""

    def __init__(self, config: AppConfig, ai_service: Optional[AIService] = None):
        self.config = config
        self.ai_service = ai_service or AIService(config)

    def translate(
        self,
        text: str,
        target_lang_code: str,
        tone: str = "Professional",
        source_lang_override: Optional[str] = None,
    ) -> TranslationOutput:
        """Validate input, detect source language, construct prompt, and obtain translation."""
        # 1. Validate parameters
        cleaned_text = validate_input_text(text, max_length=self.config.max_input_length)
        valid_target_code = validate_target_language(target_lang_code)
        valid_tone = validate_tone(tone)

        target_lang_name = SUPPORTED_LANGUAGES.get(valid_target_code, valid_target_code)

        # 2. Language detection
        if source_lang_override and source_lang_override != "auto":
            source_info = DetectionResult(
                code=source_lang_override,
                name=SUPPORTED_LANGUAGES.get(source_lang_override, source_lang_override),
                is_supported=source_lang_override in SUPPORTED_LANGUAGES,
                confidence=1.0,
            )
        else:
            source_info = detect_language(cleaned_text)

        # 3. Build engineered prompt
        system_prompt, user_prompt = build_translation_prompt(
            text=cleaned_text,
            target_language_name=target_lang_name,
            tone=valid_tone,
            source_language_name=source_info.name,
        )

        # 4. Execute translation
        translated_text = self.ai_service.generate_chat_completion(
            system_prompt=system_prompt,
            user_message=user_prompt,
        )

        rtl_status = is_rtl_language(valid_target_code)

        return TranslationOutput(
            original_text=cleaned_text,
            translated_text=translated_text,
            target_language_code=valid_target_code,
            target_language_name=target_lang_name,
            detected_source=source_info,
            tone=valid_tone,
            is_rtl=rtl_status,
        )
