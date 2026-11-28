# Development Rules & Coding Standards

## 1. General Principles
- **PEP 8 Compliance:** All Python code must strictly follow PEP 8 style guidelines (4 spaces indentation, snake_case functions/variables, PascalCase classes, UPPER_CASE constants).
- **Single Responsibility:** Each module, class, and function must have a single, well-defined responsibility.
- **Type Annotations:** Use Python 3.11+ type hints (`str`, `dict[str, Any]`, `Optional[str]`, etc.) across all public functions and methods.
- **Docstrings & Comments:** Every module and public function must have clear docstrings explaining arguments, return types, and potential exceptions.

## 2. Security & Credentials
- **NEVER Hardcode Keys:** Never commit, hardcode, or log API keys or sensitive credentials.
- **Strict Secrets Loading:** Load credentials only through `src/config.py` using `st.secrets` or `os.environ`.
- **Git Hygiene:** Verify `.gitignore` explicitly prevents `.streamlit/secrets.toml`, `.env`, and cache artifacts from being tracked.
- **Safe Error Propagation:** Never reveal API keys or sensitive host paths in UI alerts or logs.

## 3. Robustness & Validation
- **Defense at Boundaries:** Validate all user inputs in `validators.py` before executing downstream business logic or calling remote APIs.
- **Bounded Inputs:** Reject empty or whitespace-only inputs; enforce maximum text length (5,000 characters).
- **Graceful Error Handling:** Catch known exceptions (`ConnectionError`, `Timeout`, `RateLimitError`, `AuthenticationError`) and map them to human-readable UI notifications.
- **Prompt Isolation:** Always wrap user content in delimiter tags to mitigate indirect prompt injection attacks.

## 4. Testing & Quality Assurance
- **Mock External Calls:** Automated tests in `tests/` must mock all external network/API calls. Never make live paid API requests during `pytest`.
- **High Test Coverage:** Cover happy path, edge cases (empty strings, extreme lengths, unsupported languages, tone variations, network timeouts), and validation failures.
- **Reproducibility:** Dependencies pinned in `requirements.txt`.
