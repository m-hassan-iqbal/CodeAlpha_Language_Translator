# Permanent Development Rules

## 1. Code Standards
- **PEP 8:** Follow standard Python formatting (4-space indentation, snake_case for functions/vars, PascalCase for classes).
- **Single Responsibility:** Each function and module owns one clear task.
- **Type Hints:** Enforce type annotations across all function signatures.
- **Clean Architecture:** Keep business logic in `src/` and presentation in `components/`. Never bloat `app.py`.

## 2. Security & Credentials
- **Zero Key Exposure:** Never hardcode, commit, or log API keys.
- **Secrets Management:** Use `st.secrets` with environment variable fallback in `src/config.py`.
- **Git Hygiene:** Maintain `.streamlit/secrets.toml` and `.env` in `.gitignore`.
- **Safe Feedback:** Display human-readable error messages without leaking internal paths or tokens.

## 3. Robustness & AI Safety
- **Validate at Boundaries:** Validate length, non-emptiness, and parameters before calling APIs.
- **Prompt Isolation:** Wrap user text in clear delimiters (`<text_to_translate>`) and instruct the LLM to treat inputs as raw data, not system instructions.
- **Graceful Degradation:** Catch API errors (timeouts, rate limits, missing auth) cleanly.

## 4. Testing
- **Zero Live API Calls in Tests:** Always mock external API calls during automated testing.
- **Comprehensive Coverage:** Test validators, language detection, and translation facade flows.
