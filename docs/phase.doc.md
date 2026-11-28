# Phase-Wise Development Roadmap

## Phase Overview

| Phase | Focus | Key Output | Status |
|---|---|---|---|
| **Phase 1** | Scaffolding & Setup | Folder structure, dependencies, docs, secrets template | Done |
| **Phase 2** | Core Domain | `config.py`, `validators.py`, `language_detector.py`, unit tests | Done |
| **Phase 3** | AI Service & Facade | `prompts.py`, `ai_service.py`, `translator.py`, mocked tests | Done |
| **Phase 4** | UI Components | `sidebar.py`, `input_section.py`, `output_section.py`, `app.py` | Done |
| **Phase 5** | Verification & QA | Validation checks, RTL testing, error handling, full pytest run | Done |
| **Phase 6** | Deployment & Docs | GitHub readiness, `README.md`, Streamlit Cloud instructions | Done |

---

## Phase Details

### Phase 1: Setup & Initialization
- Create clean directory structure (`src/`, `components/`, `tests/`, `docs/`, `.streamlit/`).
- Configure `requirements.txt`, `.gitignore`, `LICENSE`, and secrets example.

### Phase 2: Configuration & Validation
- Implement centralized config loader (`st.secrets` + env fallback).
- Build boundary validators (character count, empty input, allowed options).
- Integrate local heuristic language detection (`langdetect`).

### Phase 3: AI Translation Engine
- Engineer prompts enforcing contextual translation, tone adaptation, and prompt safety.
- Build OpenAI-compatible client wrapper (`AIService`) with error classification.
- Build high-level orchestrator facade (`Translator`).

### Phase 4: UI & Ergonomics
- Implement input card with live character counter.
- Implement output card with RTL script detection and one-click copy button.
- Build sidebar showing system status and supported languages.

### Phase 5: Testing & QA
- Unit tests for validators, detector, and translation orchestration.
- Verified edge cases: empty strings, long text (> 5000 chars), missing credentials.

### Phase 6: Cloud Deployment
- Finalize production `README.md` and repository setup for Streamlit Community Cloud.
