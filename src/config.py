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

    # 1. Safely parse Streamlit secrets
    try:
        import streamlit as st

        if hasattr(st, "secrets") and st.secrets:
            # Check nested [ai] section
            if "ai" in st.secrets:
                ai_sec = st.secrets["ai"]
                api_key = str(ai_sec.get("api_key", ""))
                model = str(ai_sec.get("model", model))
                raw_base_url = ai_sec.get("base_url", None)
                if raw_base_url and str(raw_base_url).strip():
                    base_url = str(raw_base_url).strip()

            # Check flat secrets fallback
            if not api_key and "api_key" in st.secrets:
                api_key = str(st.secrets.get("api_key", ""))
            if "model" in st.secrets and model == "gpt-4o-mini":
                model = str(st.secrets.get("model", model))
            if "base_url" in st.secrets and not base_url:
                base_url = str(st.secrets.get("base_url", ""))

            # Check [app] section
            if "app" in st.secrets:
                app_sec = st.secrets["app"]
                max_len = int(app_sec.get("max_input_length", max_len))
                timeout_sec = int(app_sec.get("request_timeout_seconds", timeout_sec))
    except Exception:
        pass

    # 2. Fallback to standard environment variables
    if not api_key:
        api_key = os.getenv("AI_API_KEY", "") or os.getenv("OPENAI_API_KEY", "") or os.getenv("GROQ_API_KEY", "") or os.getenv("GEMINI_API_KEY", "")
    if "AI_MODEL" in os.environ:
        model = os.environ["AI_MODEL"]
    if "AI_BASE_URL" in os.environ:
        base_url = os.environ["AI_BASE_URL"]

    # 3. Clean values
    api_key = api_key.strip()
    model = model.strip()
    if base_url:
        base_url = base_url.strip()

    return AppConfig(
        api_key=api_key,
        model=model,
        base_url=base_url if base_url else None,
        max_input_length=max_len,
        timeout_seconds=timeout_sec,
    )
