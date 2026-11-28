"""Input section component for source text, tone, and language selection."""

import streamlit as st
from src.config import SUPPORTED_LANGUAGES, SUPPORTED_TONES, AppConfig


def render_input_section(config: AppConfig) -> dict:
    """
    Render text input area, language selectors, tone options, and translate button.
    Returns a dictionary of current user inputs.
    """
    st.subheader("1. Enter Text & Settings")

    source_text = st.text_area(
        label="Source Text",
        placeholder="Type or paste the text you want to translate here (e.g. 'I am looking forward to working with you.')...",
        height=160,
        help=f"Maximum allowed length: {config.max_input_length} characters.",
        key="source_text_input",
    )

    current_len = len(source_text) if source_text else 0
    char_color = "red" if current_len > config.max_input_length else "gray"
    st.markdown(
        f"<div style='text-align: right; color: {char_color}; font-size: 0.85rem; margin-top: -10px;'>"
        f"Characters: {current_len} / {config.max_input_length}</div>",
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        target_options = {code: name for code, name in SUPPORTED_LANGUAGES.items() if code != "auto"}
        lang_codes = list(target_options.keys())
        default_target_idx = lang_codes.index("ur") if "ur" in lang_codes else 0

        target_code = st.selectbox(
            label="Target Language",
            options=lang_codes,
            index=default_target_idx,
            format_func=lambda code: f"{target_options[code]} ({code})",
            help="Select the language you want to translate into.",
            key="target_lang_select",
        )

    with col2:
        selected_tone = st.radio(
            label="Communication Tone",
            options=SUPPORTED_TONES,
            index=0,
            horizontal=True,
            help="Choose the interpersonal communication style for the translation.",
            key="tone_radio",
        )

    st.markdown("<br>", unsafe_allow_html=True)
    translate_clicked = st.button("🚀 Translate Text", type="primary", use_container_width=True)

    return {
        "text": source_text,
        "target_code": target_code,
        "tone": selected_tone,
        "translate_clicked": translate_clicked,
    }
