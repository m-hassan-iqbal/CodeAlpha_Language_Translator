"""Output section component for rendering translated text with clipboard copy."""

import streamlit as st
from typing import Optional
from src.translator import TranslationOutput


def render_output_section(result: Optional[TranslationOutput]) -> None:
    """Render translation result card, detected language badge, and copy functionality."""
    st.subheader("2. Translation Output")

    if not result:
        st.info("Your translated text will appear here once you click 'Translate Text'.")
        return

    det_name = result.detected_source.name
    det_code = result.detected_source.code
    target_name = result.target_language_name
    tone_badge = result.tone

    badge_html = f"""
    <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px;">
        <span style="background-color: #E2E8F0; color: #1E293B; padding: 4px 10px; border-radius: 9999px; font-size: 0.85rem; font-weight: 500;">
            🌐 Detected: <strong>{det_name}</strong> ({det_code})
        </span>
        <span style="background-color: #DBEAFE; color: #1E40AF; padding: 4px 10px; border-radius: 9999px; font-size: 0.85rem; font-weight: 500;">
            🎯 Target: <strong>{target_name}</strong>
        </span>
        <span style="background-color: #FEF3C7; color: #92400E; padding: 4px 10px; border-radius: 9999px; font-size: 0.85rem; font-weight: 500;">
            🎭 Tone: <strong>{tone_badge}</strong>
        </span>
    </div>
    """
    st.markdown(badge_html, unsafe_allow_html=True)

    direction_style = "direction: rtl; text-align: right;" if result.is_rtl else "direction: ltr; text-align: left;"
    
    card_html = f"""
    <div style="background-color: #F8FAFC; border: 1px solid #CBD5E1; border-radius: 8px; padding: 18px; margin-bottom: 14px; min-height: 120px; font-size: 1.15rem; line-height: 1.6; color: #0F172A; {direction_style}">
        {result.translated_text}
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)

    st.caption("📋 One-click copy:")
    st.code(result.translated_text, language="")
