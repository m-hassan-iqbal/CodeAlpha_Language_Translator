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
