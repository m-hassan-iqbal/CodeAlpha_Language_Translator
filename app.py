"""
AI-Powered Language Translation Assistant
Main Streamlit application entry point.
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
    page_title="AI Translation Assistant",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)


def main():
    """Main application orchestrator."""
    st.markdown(
        """
        <style>
        .main-title {
            font-size: 2.2rem;
            font-weight: 700;
            color: #1E293B;
            margin-bottom: 0.2rem;
        }
        .sub-title {
            font-size: 1.05rem;
            color: #64748B;
            margin-bottom: 1.5rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # 2. Header
    st.markdown('<div class="main-title">AI-Powered Language Translation Assistant</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-title">"Translate beyond words. Understand the meaning, preserve the context, and communicate naturally."</div>',
        unsafe_allow_html=True,
    )

    # 3. Load Configuration
    config = load_config()

    # 4. Render Sidebar
    render_sidebar(config)

    # 5. Initialize Session State
    if "translation_result" not in st.session_state:
        st.session_state.translation_result = None

    # 6. Main Translation Area
    inputs = render_input_section(config)

    # 7. Action Handling
    if inputs["translate_clicked"]:
        try:
            translator = Translator(config)
            with st.spinner("Analyzing context, tone, and translating..."):
                output = translator.translate(
                    text=inputs["text"],
                    target_lang_code=inputs["target_code"],
                    tone=inputs["tone"],
                )
                st.session_state.translation_result = output
                st.toast("Translation generated successfully!", icon="✅")

        except ValidationError as val_err:
            st.warning(f"⚠️ Validation Notice: {str(val_err)}")
        except MissingCredentialsError as cred_err:
            st.error(
                f"🔑 Configuration Error: {str(cred_err)}\n\n"
                "Please configure your `api_key` under `[ai]` in `.streamlit/secrets.toml` "
                "or Streamlit Community Cloud App Settings."
            )
        except AIServiceError as ai_err:
            st.error(f"❌ Translation Service Error: {str(ai_err)}")
        except Exception as err:
            st.error(f"❌ An unexpected error occurred: {str(err)}")

    # 8. Render Output Area
    st.markdown("---")
    render_output_section(st.session_state.translation_result)


if __name__ == "__main__":
    main()
