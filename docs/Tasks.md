# Development Tasks & Tracking Checklist

## Phase 1: Planning, Setup & Documentation
- [x] Create project structure (`src/`, `components/`, `tests/`, `docs/`, `.streamlit/`) `(P0)`
- [x] Write PRD.md `(P0)`
- [x] Write Architecture.md `(P0)`
- [x] Write Rules.md `(P0)`
- [x] Write phase.doc.md `(P0)`
- [x] Write Design.md `(P0)`
- [x] Write Tasks.md `(P0)`
- [x] Write Memory.md `(P0)`
- [x] Configure `requirements.txt`, `.gitignore`, and `secrets.toml.example` `(P0)`
- [x] Add MIT `LICENSE` `(P1)`

## Phase 2: Configuration, Validation & Detection
- [x] Implement `src/config.py` (`st.secrets` + env fallback) `(P0)`
- [x] Implement `src/validators.py` (empty, length bounds, tone/language validation) `(P0)`
- [x] Implement `src/language_detector.py` (local `langdetect` integration) `(P0)`
- [x] Unit test validators (`tests/test_validators.py`) `(P0)`
- [x] Unit test language detector (`tests/test_language_detector.py`) `(P0)`

## Phase 3: AI Service & Translation Engine
- [x] Implement `src/prompts.py` (prompt templates, tone rules, safety boundaries) `(P0)`
- [x] Implement `src/ai_service.py` (OpenAI-compatible client with error handling) `(P0)`
- [x] Implement `src/translator.py` (orchestration facade) `(P0)`
- [x] Unit test translator with mocked API calls (`tests/test_translator.py`) `(P0)`

## Phase 4: Streamlit UI
- [x] Implement `components/sidebar.py` (status, language guide, model info) `(P0)`
- [x] Implement `components/input_section.py` (text area, counter, tone selection) `(P0)`
- [x] Implement `components/output_section.py` (RTL/LTR text card, badges, copy button) `(P0)`
- [x] Implement `app.py` (state handling, layout, error alerts) `(P0)`

## Phase 5: Verification & Quality Assurance
- [x] Verify empty input & whitespace rejection `(P0)`
- [x] Verify character limit enforcement (5,000 chars) `(P0)`
- [x] Verify English &harr; Urdu translations across all 3 tones `(P0)`
- [x] Verify missing credentials banner and safe error propagation `(P0)`
- [x] Verify all unit tests pass with mocked network `(P0)`

## Phase 6: Deployment & Final Delivery
- [x] Comprehensive `README.md` with Streamlit Cloud setup instructions `(P0)`
- [x] Ensure repository is GitHub-ready for immediate deployment `(P0)`
