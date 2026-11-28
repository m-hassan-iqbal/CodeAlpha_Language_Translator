"""Bespoke output component featuring card styling, native script detection, and copy ergonomics."""

import streamlit as st
from typing import Optional
from src.translator import TranslationOutput


def render_output_section(result: Optional[TranslationOutput]) -> None:
    """Render translation outcome in an elevated preview canvas."""
    st.markdown(
        """
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.6rem;">
            <div style="font-size: 1.15rem; font-weight: 700; color: #1E293B; letter-spacing: -0.01em;">
                ✨ Refined Translation
            </div>
            <span style="font-size: 0.8rem; color: #10B981; font-weight: 600; background: #ECFDF5; padding: 2px 8px; border-radius: 6px;">
                Ready to Send
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not result:
        st.markdown(
            """
            <div style="background: #F8FAFC; border: 1.5px dashed #CBD5E1; border-radius: 16px; padding: 3rem 2rem; text-align: center; color: #64748B;">
                <div style="font-size: 2.2rem; margin-bottom: 0.6rem;">🌐</div>
                <div style="font-size: 1.05rem; font-weight: 600; color: #334155; margin-bottom: 0.3rem;">Awaiting your text</div>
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

    # Premium Pill Badges
    badges_html = f"""
    <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 1rem;">
        <span style="background: #F1F5F9; color: #334155; padding: 5px 12px; border-radius: 100px; font-size: 0.82rem; font-weight: 600; border: 1px solid #E2E8F0;">
            🌐 Source: <strong>{det_name}</strong> ({det_code})
        </span>
        <span style="background: #EEF2FF; color: #4338CA; padding: 5px 12px; border-radius: 100px; font-size: 0.82rem; font-weight: 600; border: 1px solid #C7D2FE;">
            🎯 Target: <strong>{target_name}</strong>
        </span>
        <span style="background: #FEF3C7; color: #92400E; padding: 5px 12px; border-radius: 100px; font-size: 0.82rem; font-weight: 600; border: 1px solid #FDE68A;">
            🎭 Style: <strong>{tone_badge}</strong>
        </span>
    </div>
    """
    st.markdown(badges_html, unsafe_allow_html=True)

    # Direction-Aware Card (Urdu/Arabic RTL or LTR)
    direction_style = "direction: rtl; text-align: right; font-family: 'Noto Nastaliq Urdu', 'Segoe UI', Tahoma, sans-serif;" if result.is_rtl else "direction: ltr; text-align: left;"
    
    card_html = f"""
    <div style="background: #FFFFFF; border: 1px solid #E2E8F0; border-left: 4px solid #6366F1; border-radius: 14px; padding: 1.4rem 1.6rem; min-height: 180px; box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.05); {direction_style}">
        <div style="font-size: 1.25rem; line-height: 1.75; color: #0F172A; font-weight: 500;">
            {result.translated_text}
        </div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)

    # One-Click Copy Container
    st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)
    st.caption("📋 One-click clipboard copy:")
    st.code(result.translated_text, language="")
