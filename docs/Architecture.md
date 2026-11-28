# System Architecture

## 1. Architecture Overview
A modular, layered architecture separating presentation, core domain logic, and external AI providers.

```mermaid
flowchart TD
    User["User / Browser"] <--> App["app.py"]
    
    subgraph UI_Layer["UI Layer"]
        Sidebar["components/sidebar.py"]
        InputSec["components/input_section.py"]
        OutputSec["components/output_section.py"]
    end
    
    subgraph Core_Domain["Core Domain"]
        Config["src/config.py"]
        Validator["src/validators.py"]
        Detector["src/language_detector.py"]
        Prompts["src/prompts.py"]
        AIService["src/ai_service.py"]
        Translator["src/translator.py"]
    end
    
    App --> Sidebar
    App --> InputSec
    App --> OutputSec
    App --> Translator
    Translator --> Config
    Translator --> Validator
    Translator --> Detector
    Translator --> Prompts
    Translator --> AIService
    AIService --> LLM["External LLM (OpenAI / Groq / Gemini)"]
```

## 2. Component Responsibilities
| Module | Responsibility |
|---|---|
| `app.py` | UI layout orchestrator, state management, and top-level error capture. |
| `src/config.py` | Centralized secrets management (`st.secrets` & environment variables). |
| `src/validators.py` | Boundary validation (empty text, length limits, allowed tones/languages). |
| `src/language_detector.py` | Fast zero-cost local language detection (`langdetect`). |
| `src/prompts.py` | Tone instructions and prompt-injection-safe delimiter formatting. |
| `src/ai_service.py` | OpenAI-compatible client wrapper with retry, timeout, and error mapping. |
| `src/translator.py` | High-level facade coordinating validation, detection, prompts, and AI calls. |
| `components/` | Reusable Streamlit UI components (Input, Output with RTL & Copy, Sidebar). |

## 3. Data Flow
1. **Input:** User enters text, selects target language and tone.
2. **Validation:** `validators.py` checks bounds (1–5000 chars, valid tone).
3. **Detection:** `language_detector.py` identifies source language locally.
4. **Prompting:** `prompts.py` packages text inside `<text_to_translate>` data tags.
5. **AI Execution:** `ai_service.py` invokes LLM chat completion.
6. **Presentation:** Result displayed in `output_section.py` with RTL/LTR styling and copy button.

## 4. Security Architecture
- **No Hardcoded Keys:** Secrets loaded via `st.secrets` (Streamlit Cloud & `.streamlit/secrets.toml`).
- **Prompt Isolation:** User text treated strictly as untrusted data to mitigate prompt injection.
- **Sanitized Errors:** Internal stack traces and keys masked from user alerts.
