"""Bespoke output component with dynamic Dark/Light theme readability."""

import streamlit as st
from typing import Optional
from src.translator import TranslationOutput


def render_output_section(result: Optional[TranslationOutput]) -> None:
    """Render translation outcome in a high-contrast, theme-adaptive preview canvas."""
    st.markdown(
        """
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.6rem;">
            <div style="font-size: 1.15rem; font-weight: 700; color: var(--brand-text-main, #0F172A); letter-spacing: -0.01em;">
                ✨ Refined Translation
            </div>
            <span style="font-size: 0.8rem; color: #10B981; font-weight: 600; background: rgba(16, 185, 129, 0.15); padding: 2px 8px; border-radius: 6px;">
                Ready to Send
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not result:
        st.markdown(
            """
            <div style="background: var(--brand-output-bg, rgba(255, 255, 255, 0.5)); border: 1.5px dashed var(--brand-card-border, #CBD5E1); border-radius: 16px; padding: 3rem 2rem; text-align: center; color: var(--brand-text-muted, #94A3B8);">
                <div style="font-size: 2.2rem; margin-bottom: 0.6rem;">🌐</div>
                <div style="font-size: 1.05rem; font-weight: 600; color: var(--brand-text-main, #E2E8F0); margin-bottom: 0.3rem;">Awaiting your text</div>
                <div style="font-size: 0.88rem; max-width: 340px; margin: 0 auto; line-height: 1.5;">
                    Enter your phrase on the left, pick your desired tone, and let Lumina craft your translation.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    det_name = result.detected_source.name
    det_code = result.detected_source.code
    target_name = result.target_language_name
    tone_badge = result.tone

    # Theme-Adaptive Badges
    badges_html = f"""
    <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 1rem;">
        <span style="background: var(--brand-badge-bg, rgba(100, 116, 139, 0.15)); color: var(--brand-text-sub, #E2E8F0); padding: 5px 12px; border-radius: 100px; font-size: 0.82rem; font-weight: 600; border: 1px solid var(--brand-badge-border, rgba(148, 163, 184, 0.2));">
            🌐 Source: <strong>{det_name}</strong> ({det_code})
        </span>
        <span style="background: rgba(99, 102, 241, 0.15); color: #818CF8; padding: 5px 12px; border-radius: 100px; font-size: 0.82rem; font-weight: 600; border: 1px solid rgba(99, 102, 241, 0.3);">
            🎯 Target: <strong>{target_name}</strong>
        </span>
        <span style="background: rgba(245, 158, 11, 0.15); color: #FBBF24; padding: 5px 12px; border-radius: 100px; font-size: 0.82rem; font-weight: 600; border: 1px solid rgba(245, 158, 11, 0.3);">
            🎭 Style: <strong>{tone_badge}</strong>
        </span>
    </div>
    """
    st.markdown(badges_html, unsafe_allow_html=True)

    # Direction-Aware Output Card with High-Contrast Text
    direction_style = "direction: rtl; text-align: right; font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif;" if result.is_rtl else "direction: ltr; text-align: left;"
    
    card_html = f"""
    <div style="background: var(--brand-output-bg, rgba(255, 255, 255, 0.9)); border: 1px solid var(--brand-card-border, #334155); border-left: 4px solid #6366F1; border-radius: 14px; padding: 1.4rem 1.6rem; min-height: 180px; box-shadow: var(--brand-card-shadow); {direction_style}">
        <div style="font-size: 1.25rem; line-height: 1.75; color: var(--brand-text-main, #F8FAFC); font-weight: 500;">
            {result.translated_text}
        </div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)

    # Copy block
    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
    st.caption("📋 One-click clipboard copy:")
    st.code(result.translated_text, language="")
