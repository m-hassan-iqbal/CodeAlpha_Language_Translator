"""Bespoke sidebar component supporting both dark and light themes."""

import streamlit as st
from src.config import SUPPORTED_LANGUAGES, AppConfig


def render_sidebar(config: AppConfig) -> None:
    """Render a polished, branded sidebar with system telemetry and language catalog."""
    with st.sidebar:
        # Mini brand mark
        st.markdown(
            """
            <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 1rem;">
                <div style="background: linear-gradient(135deg, #4338CA 0%, #6366F1 100%); color: white; width: 38px; height: 38px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 1.2rem; font-weight: 700; box-shadow: 0 4px 12px rgba(79, 70, 229, 0.4);">
                    L
                </div>
                <div>
                    <div style="font-weight: 800; font-size: 1.15rem; color: var(--brand-text-main, #F8FAFC); letter-spacing: -0.02em;">LuminaTranslate</div>
                    <div style="font-size: 0.75rem; color: var(--brand-text-muted, #94A3B8); font-weight: 500;">AI Translation Engine</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.caption("Context-Aware Cross-Border Communication")
        st.markdown("<hr style='margin: 0.8rem 0; border: none; border-top: 1px solid var(--brand-card-border, rgba(148, 163, 184, 0.2));'>", unsafe_allow_html=True)

        # Telemetry Status
        st.markdown("<div style='font-size: 0.85rem; font-weight: 700; color: var(--brand-text-sub, #CBD5E1); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;'>⚡ Engine Status</div>", unsafe_allow_html=True)

        if config.api_key:
            st.markdown(
                f"""
                <div style="background: rgba(34, 197, 94, 0.12); border: 1px solid rgba(34, 197, 94, 0.3); border-radius: 10px; padding: 10px 14px; margin-bottom: 1rem;">
                    <div style="color: #4ADE80; font-weight: 700; font-size: 0.85rem; display: flex; align-items: center; gap: 6px;">
                        <span style="display: inline-block; width: 8px; height: 8px; background: #22C55E; border-radius: 50%;"></span>
                        Active & Accelerated
                    </div>
                    <div style="font-size: 0.78rem; color: var(--brand-text-muted, #94A3B8); margin-top: 4px; font-family: monospace;">
                        Model: {config.model}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.warning("⚠️ API Key Missing in Streamlit Secrets")

        st.markdown("<div style='font-size: 0.85rem; font-weight: 700; color: var(--brand-text-sub, #CBD5E1); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;'>🎨 Communication Tones</div>", unsafe_allow_html=True)
        st.markdown(
            """
            - **Professional:** Polished, diplomatic, business-ready.
            - **Formal:** High honorifics, respectful, traditional.
            - **Casual:** Idiomatic, natural, friendly.
            """
        )

        st.markdown("<hr style='margin: 0.8rem 0; border: none; border-top: 1px solid var(--brand-card-border, rgba(148, 163, 184, 0.2));'>", unsafe_allow_html=True)
        st.markdown("<div style='font-size: 0.85rem; font-weight: 700; color: var(--brand-text-sub, #CBD5E1); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;'>🌍 Supported Languages</div>", unsafe_allow_html=True)

        langs = [f"- **{name}** (`{code}`)" for code, name in SUPPORTED_LANGUAGES.items() if code != "auto"]
        with st.expander(f"View Catalog ({len(langs)})", expanded=False):
            st.markdown("\n".join(langs))

        st.markdown("<hr style='margin: 1rem 0; border: none; border-top: 1px solid var(--brand-card-border, rgba(148, 163, 184, 0.2));'>", unsafe_allow_html=True)
        st.caption("Crafted with Streamlit & Groq LPU Inference")
