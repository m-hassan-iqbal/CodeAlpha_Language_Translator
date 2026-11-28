# Phase-Wise Development Roadmap

## Phase 1: Project Initialization and Environment Setup
- **Objective:** Establish the project foundation, directory structure, dependency configurations, and documentation.
- **Tasks:**
  - Create directory structure (`src/`, `components/`, `tests/`, `docs/`, `.streamlit/`).
  - Draft all 7 mandatory documentation files in `docs/`.
  - Create `requirements.txt`, `.gitignore`, `LICENSE`, and `.streamlit/secrets.toml.example`.
- **Expected Output:** Clean repository scaffolding with full documentation and configuration templates.
- **Dependencies:** None.
- **Completion Criteria:** All directories and baseline files exist; git ignore verifies secret isolation.

## Phase 2: Configuration, Validation & Detection Core
- **Objective:** Implement foundational configuration, input validation, and language detection services.
- **Tasks:**
  - Implement `src/config.py` with `st.secrets` and environment variable fallback.
  - Implement `src/validators.py` for text lengths, empty inputs, and options validation.
  - Implement `src/language_detector.py` using `langdetect` with graceful fallbacks.
  - Write unit tests for validators and language detection in `tests/`.
- **Expected Output:** Working, tested validation and language detection modules.
- **Dependencies:** Phase 1.
- **Completion Criteria:** `pytest tests/test_validators.py tests/test_language_detector.py` passes 100%.

## Phase 3: AI Service & Prompt Engineering
- **Objective:** Build robust contextual translation prompt templates and LLM API client.
- **Tasks:**
  - Implement `src/prompts.py` supporting Formal, Casual, and Professional tones with prompt injection boundaries.
  - Implement `src/ai_service.py` with OpenAI-compatible API connectivity, timeout, and retry handling.
  - Implement `src/translator.py` as orchestrating facade.
  - Write unit tests in `tests/test_translator.py` mocking LLM responses.
- **Expected Output:** End-to-end translation logic executable via Python.
- **Dependencies:** Phase 2.
- **Completion Criteria:** Unit tests in `tests/test_translator.py` execute successfully with mocked network.

## Phase 4: Streamlit UI Components & Orchestration
- **Objective:** Build a responsive, professional Streamlit interface.
- **Tasks:**
  - Implement `components/sidebar.py` (information, model status, language catalog).
  - Implement `components/input_section.py` (text area, char counter, tone selector, translate button).
  - Implement `components/output_section.py` (translation display, script detection, one-click copy button).
  - Connect components within `app.py` with session state and error boundaries.
- **Expected Output:** Full interactive Streamlit web application.
- **Dependencies:** Phase 3.
- **Completion Criteria:** Application renders cleanly with responsive UI, feedback alerts, and functional copy action.

## Phase 5: Verification, Edge Case Hardening & Quality Assurance
- **Objective:** Perform thorough manual and automated verification against all MVP requirements.
- **Tasks:**
  - Verify empty input handling.
  - Verify Urdu-to-English and English-to-Urdu with Professional/Formal/Casual tones.
  - Verify long text validation (> 5,000 characters).
  - Verify missing secret alerts and API failure resilience.
  - Run full test suite with coverage report.
- **Expected Output:** Defect-free, verified application.
- **Dependencies:** Phase 4.
- **Completion Criteria:** Complete pytest suite passing without warnings or failures.

## Phase 6: Deployment & Final Documentation
- **Objective:** Finalize README.md, deployment instructions, and prepare repository for Streamlit Community Cloud.
- **Tasks:**
  - Write comprehensive `README.md` covering architecture, installation, Streamlit Cloud setup, and troubleshooting.
  - Update `docs/Memory.md` and `docs/Tasks.md` with final project state.
- **Expected Output:** Production-ready GitHub repository package.
- **Dependencies:** Phase 5.
- **Completion Criteria:** Project is ready for immediate deployment on Streamlit Community Cloud.
