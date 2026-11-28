"""AI service integration using an OpenAI-compatible client interface."""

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

    def _get_client(self) -> tuple[OpenAI, str]:
        """
        Initialize or retrieve the client with automatic provider routing for:
        - Google Gemini (AIza...)
        - Groq (gsk_...)
        - OpenAI (sk-...)
        """
        if not self.config.api_key:
            raise MissingCredentialsError(
                "API key not found. Please configure your key in Streamlit secrets (.streamlit/secrets.toml) "
                "or as the AI_API_KEY environment variable."
            )

        api_key = self.config.api_key.strip()
        base_url = self.config.base_url
        model = self.config.model.strip() if self.config.model else "gpt-4o-mini"

        # Auto-detect Google Gemini keys
        if api_key.startswith("AIza"):
            base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
            if "gpt" in model.lower() or "llama" in model.lower():
                model = "gemini-1.5-flash"

        # Auto-detect Groq keys
        elif api_key.startswith("gsk_"):
            base_url = "https://api.groq.com/openai/v1"
            if "gpt" in model.lower() or "gemini" in model.lower():
                model = "llama-3.1-8b-instant"

        if self._client is None:
            self._client = OpenAI(
                api_key=api_key,
                base_url=base_url,
                timeout=float(self.config.timeout_seconds),
                max_retries=2,
            )

        return self._client, model

    def generate_chat_completion(
        self,
        system_prompt: str,
        user_message: str,
        temperature: float = 0.3,
    ) -> str:
        """Call LLM completion API and extract text response."""
        client, active_model = self._get_client()

        try:
            response = client.chat.completions.create(
                model=active_model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                temperature=temperature,
            )

            choice = response.choices[0]
            content = choice.message.content
            if not content:
                raise AIServiceError("Received empty response from AI translation provider.")

            return content.strip()

        except AuthenticationError as e:
            logger.error("Authentication failed: %s", str(e))
            raise AIServiceError(
                "API Authentication failed. Please verify your Google Gemini or AI API key."
            ) from e
        except RateLimitError as e:
            logger.error("Rate limit reached: %s", str(e))
            raise AIServiceError(
                "Rate limit exceeded. Please try again in a few moments."
            ) from e
        except APITimeoutError as e:
            logger.error("Request timed out: %s", str(e))
            raise AIServiceError(
                "Translation request timed out. Please check network connectivity or try shorter text."
            ) from e
        except APIError as e:
            logger.error("API Error: %s", str(e))
            raise AIServiceError(f"AI Provider error: {e.message}") from e
        except Exception as e:
            if isinstance(e, AIServiceError):
                raise
            logger.error("Unexpected error in AIService: %s", str(e))
            raise AIServiceError(f"Unexpected error during translation: {str(e)}") from e
