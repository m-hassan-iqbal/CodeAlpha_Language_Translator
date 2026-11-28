"""
AI-Powered Language Translation Assistant
Main Streamlit application entry point with bespoke, branded UI styling.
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
    page_title="LuminaTranslate • Contextual AI Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)


def inject_custom_styles():
    """Inject editorial typography, glassmorphism cards, and premium micro-interactions."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;1,500&family=JetBrains+Mono:wght@400;500&display=swap');

        /* Root layout variables */
        :root {
            --brand-primary: #4338CA;
            --brand-gradient: linear-gradient(135deg, #4338CA 0%, #6366F1 50%, #8B5CF6 100%);
            --accent-glow: radial-gradient(circle at 50% 0%, rgba(99, 102, 241, 0.12) 0%, transparent 70%);
            --font-sans: 'Plus Jakarta Sans', -apple-system, sans-serif;
            --font-serif: 'Playfair Display', Georgia, serif;
        }

        html, body, [class*="css"] {
            font-family: var(--font-sans);
            letter-spacing: -0.015em;
        }

        /* Top Header Styling */
        .brand-header-wrapper {
            position: relative;
            padding: 1.8rem 2.2rem 2.2rem;
            margin-bottom: 2rem;
            background: linear-gradient(180deg, rgba(248, 250, 252, 0.9) 0%, rgba(241, 245, 249, 0.4) 100%);
            border: 1px solid rgba(226, 232, 240, 0.8);
            border-radius: 20px;
            box-shadow: 0 10px 30px -10px rgba(79, 70, 229, 0.07);
            backdrop-filter: blur(12px);
        }

        .brand-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: rgba(99, 102, 241, 0.1);
            color: #4F46E5;
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            padding: 5px 12px;
            border-radius: 100px;
            border: 1px solid rgba(99, 102, 241, 0.2);
            margin-bottom: 0.8rem;
        }

        .brand-headline {
            font-family: var(--font-sans);
            font-size: 2.4rem;
            font-weight: 800;
            line-height: 1.15;
            color: #0F172A;
            margin-bottom: 0.5rem;
        }

        .brand-headline span {
            background: linear-gradient(135deg, #3730A3 0%, #6366F1 50%, #9333EA 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .brand-tagline {
            font-family: var(--font-serif);
            font-size: 1.15rem;
            font-style: italic;
            color: #475569;
            margin-top: 0.2rem;
        }

        /* Studio Card Container */
        .studio-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 1.8rem;
            box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.04);
            margin-bottom: 1.5rem;
            transition: all 0.2s ease;
        }

        /* Button Enhancement */
        div.stButton > button:first-child {
            background: linear-gradient(135deg, #4F46E5 0%, #6366F1 100%) !important;
            color: #FFFFFF !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
            padding: 0.75rem 1.75rem !important;
            border-radius: 12px !important;
            border: none !important;
            box-shadow: 0 8px 24px -6px rgba(79, 70, 229, 0.45) !important;
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }

        div.stButton > button:first-child:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 12px 28px -6px rgba(79, 70, 229, 0.6) !important;
        }

        div.stButton > button:first-child:active {
            transform: translateY(0px) !important;
        }

        /* Clean text area and input boundaries */
        .stTextArea textarea {
            border-radius: 12px !important;
            border: 1px solid #CBD5E1 !important;
            font-size: 1.02rem !important;
            line-height: 1.6 !important;
            padding: 14px 16px !important;
            transition: border-color 0.15s ease, box-shadow 0.15s ease !important;
        }

        .stTextArea textarea:focus {
            border-color: #6366F1 !important;
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15) !important;
        }

        /* Tone Radio button enhancement */
        div[role="radiogroup"] {
            gap: 12px;
        }

        /* Sidebar Glassmorphism */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #F8FAFC 0%, #EEF2F6 100%) !important;
            border-right: 1px solid #E2E8F0 !important;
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
            <div class="brand-headline">Lumina<span>Translate</span></div>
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
