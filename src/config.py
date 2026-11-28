"""Application configuration loader."""

import os
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class AppConfig:
    """Holds configuration settings for the translation application."""
    api_key: str
    model: str = "gpt-4o-mini"
    base_url: Optional[str] = None
    max_input_length: int = 5000
    timeout_seconds: int = 30


SUPPORTED_LANGUAGES = {
    "auto": "Detect Automatically",
    "ur": "Urdu",
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "zh": "Chinese (Simplified)",
    "ar": "Arabic",
    "hi": "Hindi",
    "ja": "Japanese",
    "ko": "Korean",
    "it": "Italian",
    "pt": "Portuguese",
    "ru": "Russian",
    "tr": "Turkish",
}

SUPPORTED_TONES = ["Professional", "Formal", "Casual"]


def load_config() -> AppConfig:
    """Load configuration from Streamlit secrets or system environment."""
    api_key = ""
    model = "gpt-4o-mini"
    base_url = None
    max_len = 5000
    timeout_sec = 30

    # Check Streamlit secrets safely
    try:
        import streamlit as st

        if hasattr(st, "secrets"):
            if "ai" in st.secrets:
                ai_sec = st.secrets["ai"]
                api_key = ai_sec.get("api_key", "")
                model = ai_sec.get("model", model)
                base_url = ai_sec.get("base_url", None)
            if "app" in st.secrets:
                app_sec = st.secrets["app"]
                max_len = int(app_sec.get("max_input_length", max_len))
                timeout_sec = int(app_sec.get("request_timeout_seconds", timeout_sec))
    except Exception:
        pass

    # Fallback to standard environment variables
    if not api_key:
        api_key = os.getenv("AI_API_KEY", "") or os.getenv("OPENAI_API_KEY", "")
    if "AI_MODEL" in os.environ:
        model = os.environ["AI_MODEL"]
    if "AI_BASE_URL" in os.environ:
        base_url = os.environ["AI_BASE_URL"]

    return AppConfig(
        api_key=api_key.strip(),
        model=model.strip(),
        base_url=base_url.strip() if base_url else None,
        max_input_length=max_len,
        timeout_seconds=timeout_sec,
    )
