"""Bespoke input component with dark & light theme responsiveness."""

import streamlit as st
from src.config import SUPPORTED_LANGUAGES, SUPPORTED_TONES, AppConfig


def render_input_section(config: AppConfig) -> dict:
    """Render source input area adapting seamlessly to light and dark theme backgrounds."""
    st.markdown(
        """
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.6rem;">
            <div style="font-size: 1.15rem; font-weight: 700; color: var(--brand-text-main, #0F172A); letter-spacing: -0.01em;">
                ✍️ Source Text
            </div>
            <span style="font-size: 0.8rem; color: var(--brand-text-muted, #94A3B8); font-weight: 500;">
                Live Context Analysis
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Multiline text input
    source_text = st.text_area(
        label="Source Text Input",
        label_visibility="collapsed",
        placeholder="Type or paste your message here (e.g. 'I am looking forward to working with you on this initiative')...",
        height=190,
        help=f"Limit: {config.max_input_length} characters.",
        key="source_text_input",
    )

    # Clean character & word count tracker
    current_len = len(source_text) if source_text else 0
    words_count = len(source_text.split()) if source_text else 0
    char_color = "#EF4444" if current_len > config.max_input_length else "var(--brand-text-muted, #94A3B8)"

    st.markdown(
        f"""
        <div style="display: flex; justify-content: space-between; font-size: 0.82rem; color: var(--brand-text-muted, #94A3B8); margin-top: -6px; margin-bottom: 1.2rem;">
            <span>Words: <strong>{words_count}</strong></span>
            <span style="color: {char_color};">Characters: <strong>{current_len}</strong> / {config.max_input_length}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Controls Row
    col_lang, col_tone = st.columns([1, 1], gap="medium")

    with col_lang:
        st.markdown(
            "<div style='font-size: 0.9rem; font-weight: 600; color: var(--brand-text-sub, #CBD5E1); margin-bottom: 4px;'>🎯 Target Language</div>", 
            unsafe_allow_html=True
        )
        target_options = {code: name for code, name in SUPPORTED_LANGUAGES.items() if code != "auto"}
        lang_codes = list(target_options.keys())
        default_target_idx = lang_codes.index("ur") if "ur" in lang_codes else 0

        target_code = st.selectbox(
            label="Target Language",
            label_visibility="collapsed",
            options=lang_codes,
            index=default_target_idx,
            format_func=lambda code: f"{target_options[code]} ({code})",
            key="target_lang_select",
        )

    with col_tone:
        st.markdown(
            "<div style='font-size: 0.9rem; font-weight: 600; color: var(--brand-text-sub, #CBD5E1); margin-bottom: 4px;'>🎭 Communication Tone</div>", 
            unsafe_allow_html=True
        )
        selected_tone = st.radio(
            label="Tone Selector",
            label_visibility="collapsed",
            options=SUPPORTED_TONES,
            index=0,
            horizontal=True,
            key="tone_radio",
        )

    st.markdown("<div style='margin-top: 1.4rem;'></div>", unsafe_allow_html=True)
    translate_clicked = st.button("✨ Translate with Context & Tone", type="primary", use_container_width=True)

    return {
        "text": source_text,
        "target_code": target_code,
        "tone": selected_tone,
        "translate_clicked": translate_clicked,
    }
