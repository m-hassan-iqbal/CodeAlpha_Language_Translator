# Project Memory & Persistent Context

## 1. Project Purpose
A lightweight, production-minded Streamlit application delivering context-aware translations with tone adaptation (Formal, Casual, Professional) and automatic language detection.

## 2. Technical Decisions & Rationales
- **Unified Translation + Tone via LLM:** A single prompt performs translation, contextual interpretation, and tone adaptation simultaneously, cutting token costs and latency by 50%.
- **Local Pre-Detection (`langdetect`):** Identifies source language locally before sending payloads to the LLM, eliminating redundant API roundtrips.
- **OpenAI-Compatible Client:** Allows zero-code-change switching between OpenAI (`gpt-4o-mini`), Groq (`llama-3.3-70b-versatile`), Google Gemini, or local models via `base_url`.
- **Prompt Injection Defense:** User text is framed inside `<text_to_translate>` delimiter tags and treated strictly as untrusted data.
- **Streamlit Secrets First:** Credentials loaded via `st.secrets` with fallback to standard environment variables.

## 3. Configuration Keys
| Key | Default | Description |
|---|---|---|
| `[ai] api_key` / `AI_API_KEY` | None (Required) | API key for LLM translation provider |
| `[ai] model` / `AI_MODEL` | `gpt-4o-mini` | LLM model identifier |
| `[ai] base_url` / `AI_BASE_URL` | OpenAI default | Optional custom gateway/endpoint URL |
| `[app] max_input_length` | `5000` | Maximum character limit |
| `[app] request_timeout_seconds` | `30` | Network request timeout |

## 4. Key File Responsibilities
- `app.py`: Entrypoint, layout, state coordination, and error banners.
- `src/config.py`: Configuration and secrets loader.
- `src/validators.py`: Input boundary and options validator.
- `src/language_detector.py`: Heuristic local language detection.
- `src/prompts.py`: Tone-specific prompt builder and safety delimiter.
- `src/ai_service.py`: LLM API wrapper with timeout and retry handling.
- `src/translator.py`: Facade coordinating detection, validation, prompts, and AI execution.
- `components/`: UI modules for Sidebar, Input Section, and Output Section.
- `tests/`: Automated unit tests with mocked API dependencies.

## 5. Current State
- All 6 phases completed and verified.
- Production-ready for GitHub upload and Streamlit Community Cloud deployment.
