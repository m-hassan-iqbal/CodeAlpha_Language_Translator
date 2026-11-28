"""AI service integration with robust multi-provider support (Groq, Gemini, OpenAI)."""

import logging
from typing import Optional
from openai import OpenAI, APIError, APITimeoutError, AuthenticationError, RateLimitError
from src.config import AppConfig

logger = logging.getLogger(__name__)


class AIServiceError(Exception):
    """Base exception for AI translation errors."""
    pass


class MissingCredentialsError(AIServiceError):
    """Raised when the API key is missing."""
    pass


class AIService:
    """Wrapper around OpenAI-compatible chat completion APIs."""

    def __init__(self, config: AppConfig):
        self.config = config
        self._client: Optional[OpenAI] = None
        self._active_model: str = config.model

    def _initialize_client(self) -> tuple[OpenAI, str]:
        """
        Detect provider from API key or secrets and configure the OpenAI client:
        - Groq: key starts with 'gsk_'
        - Google Gemini: key starts with 'AIza'
        - OpenAI: key starts with 'sk-'
        """
        raw_key = self.config.api_key.strip() if self.config.api_key else ""
        if not raw_key:
            raise MissingCredentialsError(
                "API key not found. Please configure your key in Streamlit secrets (.streamlit/secrets.toml) "
                "or as the AI_API_KEY environment variable."
            )

        base_url = self.config.base_url
        model = self.config.model.strip() if self.config.model else "gpt-4o-mini"

        # 1. Groq Detection (Keys always start with 'gsk_')
        if raw_key.startswith("gsk_"):
            base_url = "https://api.groq.com/openai/v1"
            if "gpt" in model.lower() or "gemini" in model.lower():
                model = "llama-3.1-8b-instant"

        # 2. Google Gemini Detection (Keys always start with 'AIza')
        elif raw_key.startswith("AIza"):
            base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
            if "gpt" in model.lower() or "llama" in model.lower():
                model = "gemini-1.5-flash"

        # 3. Default OpenAI
        elif not base_url:
            base_url = "https://api.openai.com/v1"

        if base_url:
            base_url = base_url.strip()

        client = OpenAI(
            api_key=raw_key,
            base_url=base_url,
            timeout=float(self.config.timeout_seconds),
            max_retries=2,
        )

        return client, model

    def generate_chat_completion(
        self,
        system_prompt: str,
        user_message: str,
        temperature: float = 0.3,
    ) -> str:
        """Call completion API with auto-routing."""
        client, model = self._initialize_client()

        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                temperature=temperature,
            )

            if not response.choices or not response.choices[0].message:
                raise AIServiceError("Received empty response from AI translation provider.")

            content = response.choices[0].message.content
            if not content:
                raise AIServiceError("Received blank translation from AI provider.")

            return content.strip()

        except AuthenticationError as e:
            logger.error("Authentication failed: %s", str(e))
            raise AIServiceError(
                f"API Authentication failed: Please verify your API key ({model})."
            ) from e
        except RateLimitError as e:
            logger.error("Rate limit reached: %s", str(e))
            raise AIServiceError(
                "Rate limit exceeded on provider. Please wait a moment and try again."
            ) from e
        except APITimeoutError as e:
            logger.error("Request timed out: %s", str(e))
            raise AIServiceError(
                "Translation request timed out. Please check your internet connection."
            ) from e
        except APIError as e:
            logger.error("API Error: %s", str(e))
            msg = getattr(e, "message", str(e))
            raise AIServiceError(f"AI Provider error (Model '{model}'): {msg}") from e
        except Exception as e:
            if isinstance(e, AIServiceError):
                raise
            logger.error("Unexpected error in AIService: %s", str(e))
            raise AIServiceError(f"Unexpected error during translation: {str(e)}") from e
