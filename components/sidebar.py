"""Sidebar component for the translation assistant."""

import streamlit as st
from src.config import SUPPORTED_LANGUAGES, AppConfig


def render_sidebar(config: AppConfig) -> None:
    """Render informative sidebar with instructions, status, and supported languages."""
    with st.sidebar:
        st.title("🌐 AI Translator")
        st.markdown(
            "An intelligent, context-aware translation assistant designed to preserve "
            "interpersonal tone, subtle nuances, and terminology."
        )

        st.markdown("---")
        st.subheader("⚙️ System Status")

        if config.api_key:
            st.success(f"✓ AI Provider Ready\n\nModel: `{config.model}`")
        else:
            st.warning(
                "⚠️ API Key Missing\n\n"
                "Add your API key to `.streamlit/secrets.toml` or Streamlit Cloud Settings -> Secrets."
            )

        st.markdown("---")
        st.subheader("🗣️ Supported Languages")
        
        langs = [f"- **{name}** (`{code}`)" for code, name in SUPPORTED_LANGUAGES.items() if code != "auto"]
        with st.expander(f"View All ({len(langs)})", expanded=False):
            st.markdown("\n".join(langs))

        st.markdown("---")
        st.subheader("💡 Usage Tips")
        st.markdown(
            """
            - **Professional:** Best for emails, meetings, and business correspondence.
            - **Formal:** Best for legal, governmental, or dignified texts.
            - **Casual:** Best for chatting with peers and social conversation.
            """
        )

        st.markdown("---")
        st.caption("AI-Powered Translation Assistant • Streamlit Edition")
