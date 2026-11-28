# UI/UX Design Specification

## 1. Design Philosophy
- **Modern, Minimal & Functional:** Prioritize clarity, legibility, and high information-scent over decorative complexity.
- **Cognitive Ergonomics:** Group controls intuitively: inputs and intent parameters on top/left, detected signals in context, outputs prominently displayed with immediate actions.
- **Non-blocking Visual Flow:** Fluid feedback using Streamlit spinners, clean badge-style tags, and accessible alerts.

## 2. Color Palette & Typography
- **Primary Accent:** Slate Indigo (`#4F46E5` / `#6366F1`) for primary actions and highlights.
- **Backgrounds:** Clean system background (`#F8FAFC` light / `#0F172A` dark mode compatible).
- **Surface Cards:** High-contrast neutral cards (`#FFFFFF` in light / `#1E293B` in dark) with subtle borders (`#E2E8F0`).
- **Status Tints:**
  - Success: Emerald (`#10B981`)
  - Warning/Notice: Amber (`#F59E0B`)
  - Error: Crimson (`#EF4444`)
- **Typography:** System sans-serif stack (`Inter`, `-apple-system`, `BlinkMacSystemFont`, `Segoe UI`, `sans-serif`) ensuring crisp legibility across high-DPI displays.

## 3. Layout & Component Hierarchy
```text
+-------------------------------------------------------------------------+
| [Header] AI-Powered Language Translation Assistant                     |
| Context-aware translation with tone adjustment (Formal, Casual, Pro)   |
+-----------------------------------+-------------------------------------+
| [Sidebar]                         | [Main Area]                         |
| - App Overview                    | +---------------------------------+ |
| - API Status Badge                | | Source Text Input Area          | |
| - Supported Languages (20+)       | | [Char count: 42 / 5000]         | |
| - Usage Tips                      | +---------------------------------+ |
|                                   | Detected Language: English (Auto)   |
|                                   | +---------------------------------+ |
|                                   | | Target Lang: [ Urdu        v ]  | |
|                                   | | Tone:        (x) Professional   | |
|                                   | |              ( ) Formal         | |
|                                   | |              ( ) Casual         | |
|                                   | +---------------------------------+ |
|                                   | [ Translate Button (Primary) ]     |
|                                   |                                     |
|                                   | +---------------------------------+ |
|                                   | | Translation Output Card         | |
|                                   | | "میں آپ کے ساتھ کام کرنے..."    | |
|                                   | | [ Copy to Clipboard ]           | |
|                                   | +---------------------------------+ |
+-----------------------------------+-------------------------------------+
```

## 4. Input & Output Design
- **Source Input:** Full-width multiline `st.text_area` with clear placeholder text, real-time character counter, and clear/reset convenience.
- **Language Detection Pill:** Visible tag displaying detected source language (e.g. `🌐 Detected: English (en)`).
- **Target Language Selector:** Searchable `st.selectbox` containing common international languages sorted intuitively.
- **Tone Selector:** Horizontal radio button pill group:
  - **Professional:** Courteous, polished, business-oriented.
  - **Formal:** Respectful, grammatically orthodox, ceremonial.
  - **Casual:** Friendly, conversational, modern everyday idioms.
- **Output Container:** Structured card featuring:
  - Directional script support (Urdu/Arabic render right-to-left naturally).
  - Modern Copy-to-Clipboard integration using Streamlit clipboard component/st.code or custom safe JS trigger.
  - Clear translation metadata (Target language & applied tone badge).

## 5. Loading, Error & Accessibility States
- **Loading State:** `st.spinner("Analyzing context and translating...")` ensures clear feedback during API transit.
- **Validation Alerts:** Inline `st.warning()` for empty input or text exceeding length limits.
- **API Errors:** Friendly `st.error()` providing actionable instructions (e.g., "API key missing. Please configure `st.secrets['ai']['api_key']` in your settings.").
- **Accessibility:** High contrast ratios (WCAG AA compliant), standard keyboard navigation, screen-reader readable labels.
