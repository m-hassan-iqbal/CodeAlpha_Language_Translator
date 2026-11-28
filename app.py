"""
AI-Powered Language Translation Assistant
Main Streamlit application entry point with adaptive Light/Dark theme support.
"""

import streamlit as st
from src.config import load_config
from src.translator import Translator
from src.validators import ValidationError
from src.ai_service import MissingCredentialsError, AIServiceError
from components.sidebar import render_sidebar
from components.input_section import render_input_section
from components.output_section import render_output_section

# 1. Page Configuration
st.set_page_config(
    page_title="Language Translator • Contextual AI Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)


def inject_custom_styles():
    """Inject typography and theme-adaptive CSS that dynamically respects Streamlit's light/dark modes."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;1,500&display=swap');

        /* Theme-Adaptive Design Tokens using Streamlit's native CSS variables */
        :root {
            --font-sans: 'Plus Jakarta Sans', -apple-system, sans-serif;
            --font-serif: 'Playfair Display', Georgia, serif;
            
            /* Light mode defaults */
            --brand-card-bg: rgba(255, 255, 255, 0.85);
            --brand-card-border: rgba(226, 232, 240, 0.9);
            --brand-text-main: #0F172A;
            --brand-text-muted: #64748B;
            --brand-text-sub: #334155;
            --brand-header-bg: linear-gradient(180deg, rgba(248, 250, 252, 0.95) 0%, rgba(241, 245, 249, 0.6) 100%);
            --brand-card-shadow: 0 10px 30px -10px rgba(79, 70, 229, 0.08);
            --brand-output-bg: #FFFFFF;
            --brand-badge-bg: #F1F5F9;
            --brand-badge-border: #E2E8F0;
        }

        /* Dark mode overrides automatically triggered by system or Streamlit */
        @media (prefers-color-scheme: dark) {
            :root {
                --brand-card-bg: rgba(30, 41, 59, 0.7);
                --brand-card-border: rgba(51, 65, 85, 0.8);
                --brand-text-main: #F8FAFC;
                --brand-text-muted: #94A3B8;
                --brand-text-sub: #CBD5E1;
                --brand-header-bg: linear-gradient(180deg, rgba(30, 41, 59, 0.85) 0%, rgba(15, 23, 42, 0.9) 100%);
                --brand-card-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.4);
                --brand-output-bg: rgba(15, 23, 42, 0.6);
                --brand-badge-bg: rgba(51, 65, 85, 0.6);
                --brand-badge-border: rgba(71, 85, 105, 0.6);
            }
        }

        /* Streamlit Dark Theme Class Specific Overrides */
        [data-theme="dark"], .stApp[data-theme="dark"], [data-baseweb="card"] {
            --brand-card-bg: rgba(30, 41, 59, 0.7) !important;
            --brand-card-border: rgba(51, 65, 85, 0.8) !important;
            --brand-text-main: #F8FAFC !important;
            --brand-text-muted: #94A3B8 !important;
            --brand-text-sub: #CBD5E1 !important;
            --brand-header-bg: linear-gradient(180deg, rgba(30, 41, 59, 0.85) 0%, rgba(15, 23, 42, 0.9) 100%) !important;
            --brand-card-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.4) !important;
            --brand-output-bg: rgba(15, 23, 42, 0.6) !important;
            --brand-badge-bg: rgba(51, 65, 85, 0.6) !important;
            --brand-badge-border: rgba(71, 85, 105, 0.6) !important;
        }

        html, body, [class*="css"] {
            font-family: var(--font-sans);
            letter-spacing: -0.015em;
        }

        /* Top Header Styling */
        .brand-header-wrapper {
            position: relative;
            padding: 1.8rem 2.2rem;
            margin-bottom: 2rem;
            background: var(--brand-header-bg);
            border: 1px solid var(--brand-card-border);
            border-radius: 20px;
            box-shadow: var(--brand-card-shadow);
            backdrop-filter: blur(12px);
        }

        .brand-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: rgba(99, 102, 241, 0.15);
            color: #818CF8;
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            padding: 5px 12px;
            border-radius: 100px;
            border: 1px solid rgba(99, 102, 241, 0.3);
            margin-bottom: 0.8rem;
        }

        .brand-headline {
            font-family: var(--font-sans);
            font-size: 2.3rem;
            font-weight: 800;
            line-height: 1.15;
            color: var(--brand-text-main);
            margin-bottom: 0.5rem;
        }

        .brand-headline span {
            background: linear-gradient(135deg, #6366F1 0%, #A855F7 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .brand-tagline {
            font-family: var(--font-serif);
            font-size: 1.1rem;
            font-style: italic;
            color: var(--brand-text-muted);
            margin-top: 0.2rem;
        }

        /* Primary Button */
        div.stButton > button:first-child {
            background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%) !important;
            color: #FFFFFF !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
            padding: 0.75rem 1.75rem !important;
            border-radius: 12px !important;
            border: none !important;
            box-shadow: 0 8px 24px -6px rgba(99, 102, 241, 0.5) !important;
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }

        div.stButton > button:first-child:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 12px 28px -6px rgba(99, 102, 241, 0.7) !important;
        }

        /* Text Area */
        .stTextArea textarea {
            border-radius: 12px !important;
            font-size: 1.02rem !important;
            line-height: 1.6 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main():
    """Main application orchestrator."""
    inject_custom_styles()

    # 1. Branded Editorial Header
    st.markdown(
        """
        <div class="brand-header-wrapper">
            <div class="brand-badge">✨ Context-Aware Language Studio</div>
            <div class="brand-headline">Language <span>Translator</span></div>
            <div class="brand-tagline">"Translate beyond words. Understand the meaning, preserve the context, and communicate naturally."</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 2. Load Configuration
    config = load_config()

    # 3. Render Sidebar
    render_sidebar(config)

    # 4. Initialize Session State
    if "translation_result" not in st.session_state:
        st.session_state.translation_result = None

    # 5. Two-Column Studio Layout
    left_col, right_col = st.columns([1, 1], gap="large")

    with left_col:
        inputs = render_input_section(config)

    # 6. Action Execution
    if inputs["translate_clicked"]:
        try:
            translator = Translator(config)
            with st.spinner("Refining tone, preserving context & crafting translation..."):
                output = translator.translate(
                    text=inputs["text"],
                    target_lang_code=inputs["target_code"],
                    tone=inputs["tone"],
                )
                st.session_state.translation_result = output
                st.toast("Translation perfected!", icon="✨")

        except ValidationError as val_err:
            st.warning(f"⚠️ Validation Notice: {str(val_err)}")
        except MissingCredentialsError as cred_err:
            st.error(
                f"🔑 Configuration Required: {str(cred_err)}\n\n"
                "Please configure your `api_key` under `[ai]` in Streamlit Cloud Secrets."
            )
        except AIServiceError as ai_err:
            st.error(f"❌ Translation Service Error: {str(ai_err)}")
        except Exception as err:
            st.error(f"❌ Unexpected Error: {str(err)}")

    # 7. Render Output Section
    with right_col:
        render_output_section(st.session_state.translation_result)


if __name__ == "__main__":
    main()
