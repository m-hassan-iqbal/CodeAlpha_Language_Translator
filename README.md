# 🌐 AI-Powered Language Translation Assistant

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-FF4B4B.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Architecture: Clean](https://img.shields.io/badge/Architecture-Clean%20%26%20Modular-informational.svg)](docs/Architecture.md)

> *"Translate beyond words. Understand the meaning, preserve the context, and communicate naturally."*

An AI-driven web application built with Python and Streamlit. It delivers context-aware translations with tone adaptation (Formal, Casual, Professional), automatic language detection, and native RTL (Urdu, Arabic) script rendering.

---

## 🌟 Key Features

- **Context-Aware Translation:** Understands sentence-level nuance instead of literal word-for-word replacement.
- **Tone Presets:**
  - `Professional`: Polished, respectful, business-focused.
  - `Formal`: Grammatically rigorous, authoritative, and dignified.
  - `Casual`: Friendly, warm, and colloquial.
- **Automatic Language Detection:** Real-time source language identification via fast local heuristics (`langdetect`).
- **Bi-Directional Script Support:** Native Right-to-Left (RTL) styling for Urdu and Arabic; Left-to-Right (LTR) for English, Spanish, etc.
- **One-Click Copy:** Native copy-to-clipboard functionality.
- **Production Defense:** Input boundary validation (1–5,000 characters) and prompt-injection shielding.
- **Secure by Design:** Zero hardcoded keys; full support for Streamlit Secrets (`st.secrets`).

---

## 🏗️ Folder Structure

```text
ai-language-translator/
├── app.py                     # Streamlit entrypoint & orchestrator
├── src/                       # Core domain & service modules
│   ├── __init__.py
│   ├── config.py              # Configuration loader (st.secrets & env vars)
│   ├── validators.py          # Input boundary validation
│   ├── language_detector.py   # Heuristic local language detection
│   ├── prompts.py             # Context & tone-engineered prompts
│   ├── ai_service.py          # OpenAI-compatible API client & error mapping
│   └── translator.py          # Orchestration facade
├── components/                # Modular Streamlit UI components
│   ├── __init__.py
│   ├── sidebar.py             # System status & language catalog
│   ├── input_section.py       # Source input area & tone selector
│   └── output_section.py      # Output rendering, RTL cards & copy block
├── tests/                     # Automated unit test suite (mocked)
│   ├── test_validators.py
│   ├── test_language_detector.py
│   └── test_translator.py
├── docs/                      # Project documentation
│   ├── PRD.md
│   ├── Architecture.md
│   ├── Rules.md
│   ├── phase.doc.md
│   ├── Design.md
│   ├── Tasks.md
│   └── Memory.md
├── .streamlit/
│   └── secrets.toml.example   # Configuration template
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 🚀 Quickstart & Local Setup

### 1. Clone & Set Up Virtual Environment

```bash
git clone https://github.com/YOUR_USERNAME/ai-language-translator.git
cd ai-language-translator

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Credentials

Copy the example secrets file:
```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Edit `.streamlit/secrets.toml`:
```toml
[ai]
api_key = "your-actual-api-key"
model = "gpt-4o-mini"
# base_url = "https://api.openai.com/v1"   # Optional: customize for Groq, Gemini, or OpenRouter

[app]
max_input_length = 5000
request_timeout_seconds = 30
```

> **Compatible Providers:** Works with OpenAI (`gpt-4o-mini`), Groq (`llama-3.3-70b-versatile`), Google Gemini (OpenAI compat), or OpenRouter by configuring `base_url` and `model`.

### 4. Run Application

```bash
streamlit run app.py
```

### 5. Run Unit Tests

```bash
pytest tests/ -v
```

---

## ☁️ Streamlit Community Cloud Deployment

1. Push your code to your **GitHub** repository.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Click **"New app"**, select your repository, branch, and set `Main file path` to `app.py`.
4. Open **Advanced Settings** &rarr; **Secrets** and paste:
   ```toml
   [ai]
   api_key = "your-actual-api-key"
   model = "gpt-4o-mini"

   [app]
   max_input_length = 5000
   request_timeout_seconds = 30
   ```
5. Click **Deploy!**

---

## 🛡️ Security & Quality Assurance

- **Zero Key Leaks:** API keys are never hardcoded and `.streamlit/secrets.toml` is ignored by Git.
- **Untrusted Input Boundaries:** User texts are delimited inside `<text_to_translate>` tags to defend against prompt tampering.
- **Unit Tested:** Tests in `tests/` use mocked API calls, ensuring high reliability without incurring network costs during automated CI/CD runs.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
