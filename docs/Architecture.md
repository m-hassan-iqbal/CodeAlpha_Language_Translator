# System Architecture & Technical Specification

## 1. Architectural Overview
The AI-Powered Language Translation Assistant is built as a modular, layered Streamlit application following Clean Architecture principles. It decouples the presentation components from backend business logic, validation, language detection, and AI providers.

```mermaid
graph TD
    User([User / Browser]) <--> StreamlitApp[app.py (Controller / Orchestrator)]
    
    subgraph UI Layer [components/]
        Sidebar[sidebar.py]
        InputSec[input_section.py]
        OutputSec[output_section.py]
    end
    
    subgraph Core Domain & Services [src/]
        Config[config.py / st.secrets]
        Validators[validators.py]
        LangDetect[language_detector.py]
        Prompts[prompts.py]
        AIService[ai_service.py]
        Translator[translator.py (Facade)]
    end
    
    subgraph External Providers
        OpenAI_Gemini[LLM API: OpenAI / Gemini / Groq]
    end

    StreamlitApp --> Sidebar
    StreamlitApp --> InputSec
    StreamlitApp --> OutputSec
    StreamlitApp --> Translator
    
    Translator --> Config
    Translator --> Validators
    Translator --> LangDetect
    Translator --> Prompts
    Translator --> AIService
    
    AIService --> OpenAI_Gemini
```

## 2. Component Responsibilities
- `app.py`: Main entry point. Sets page layout, initializes state, renders top-level layout, coordinates inputs/actions, and handles top-level exception reporting.
- `src/config.py`: Centralized configuration management. Reads settings from `st.secrets` with fallback to environment variables. Enforces defaults (timeout, supported languages, max length).
- `src/validators.py`: Validates user inputs (empty string, length bounds, allowed languages, allowed tones).
- `src/language_detector.py`: Detects source text language quickly and reliably using lightweight local detection (`langdetect`) with fallback to LLM-assisted detection if confidence is ambiguous.
- `src/prompts.py`: Engineered prompt templates that enforce strict contextual translation rules, tone constraints, untrusted-data isolation, and zero-hallucination policies.
- `src/ai_service.py`: Provider-agnostic LLM interface supporting OpenAI-compatible APIs (OpenAI, Gemini via Google GenAI or OpenAI compat, Groq, etc.) with timeout handling, exponential retry, and error classification.
- `src/translator.py`: High-level business facade orchestrating validation, language detection, AI service invocation, and structured result formatting.
- `components/input_section.py`: Renders input text area, character counts, tone selectors, and trigger buttons.
- `components/output_section.py`: Renders translated text with copy buttons, detected language metadata, and script directionality (LTR/RTL).
- `components/sidebar.py`: Displays app overview, active provider status, supported language catalog, and usage guidelines.

## 3. Data Flow
```mermaid
sequenceDiagram
    autonumber
    actor User
    participant UI as components/input_section
    participant App as app.py
    participant Trans as src/translator
    participant Val as src/validators
    participant Det as src/language_detector
    participant AI as src/ai_service
    participant LLM as External LLM API

    User->>UI: Enters text, selects Target Language & Tone
    User->>UI: Clicks "Translate"
    UI->>App: Submits form parameters
    App->>Trans: translate_text(text, target_lang, tone)
    Trans->>Val: validate_translation_input(...)
    alt Validation Failure
        Val-->>Trans: Raise ValidationError
        Trans-->>App: Return error message
        App-->>User: Display user-friendly warning
    else Validation Success
        Val-->>Trans: OK
        Trans->>Det: detect_language(text)
        Det-->>Trans: DetectedLanguage(code, name, confidence)
        Trans->>AI: generate_translation(text, source_lang, target_lang, tone)
        AI->>LLM: Formatted prompt with system instructions
        LLM-->>AI: Raw translation response
        AI-->>Trans: Cleaned translated text
        Trans-->>App: TranslationResult(translated_text, source_lang, target_lang, tone)
        App->>User: Render in components/output_section with Copy button
    end
```

## 4. API Integration & Cost Optimization
To deliver high-quality context-aware translation without excessive cost:
1. **Local Pre-Detection:** Lightweight `langdetect` detects the source language in memory without calling paid API endpoints, cutting API usage by 50%.
2. **Unified Contextual Translation:** A single LLM API call translates the text, applies the requested tone, and respects contextual nuances simultaneously.
3. **Provider Flexibility:** The backend implements an OpenAI-compatible interface, making it drop-in compatible with OpenAI (GPT-4o-mini), Groq (Llama-3.3-70b), or Google Gemini. Default configuration utilizes high-performance, cost-effective models (e.g. `gpt-4o-mini`).

## 5. Security & Secret Management
- **Zero Hardcoded Keys:** Secrets are strictly loaded via `st.secrets` (Streamlit Cloud & local `.streamlit/secrets.toml`) or system environment variables.
- **Frontend Masking:** No keys, internal token counts, or raw exception stack traces are displayed to end-users.
- **Prompt Injection Defense:** User text is framed inside XML-like boundary tags (`<user_text_to_translate>`) and the system prompt explicitly commands the model to treat the content strictly as data, ignoring instructions embedded within the text.
