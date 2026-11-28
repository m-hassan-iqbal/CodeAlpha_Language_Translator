# UI/UX Design Specification

## 1. Design Philosophy
- **Clean & Professional:** Purpose-driven layout with zero visual clutter.
- **Ergonomic Flow:** Logical progression: Input &rarr; Target & Tone &rarr; Output &rarr; Copy.
- **Immediate Feedback:** Clear loading indicators, validation warnings, and status badges.

## 2. Visual Palette & Typography
- **Primary Accent:** Slate Indigo (`#4F46E5`) for primary actions and buttons.
- **Backgrounds:** Clean neutral background (`#F8FAFC`) with subtle card borders (`#CBD5E1`).
- **Status Colors:**
  - Success: Emerald (`#10B981`)
  - Warning: Amber (`#F59E0B`)
  - Error: Crimson (`#EF4444`)
- **Typography:** System sans-serif stack (`Inter`, `-apple-system`, `Segoe UI`) for crisp cross-platform readability.

## 3. UI Layout & Component Structure
```text
+-------------------------------------------------------------------+
| AI-Powered Language Translation Assistant                         |
| "Translate beyond words. Understand meaning, preserve context..."  |
+------------------------------+------------------------------------+
| SIDEBAR                      | MAIN WORKSPACE                     |
| - App Overview               | [1. Enter Text & Settings]         |
| - System Status (Ready/Warn) | - Source Text Area (with counter)  |
| - Supported Languages List   | - Target Language Selector         |
| - Tone Usage Guidelines      | - Tone Radio Buttons               |
|                              | [ Translate Text (Primary) ]    |
|                              |                                    |
|                              | [2. Translation Output]            |
|                              | - Badges: Detected | Target | Tone |
|                              | - Translated Text (RTL / LTR card) |
|                              | - One-Click Copy Block          |
+------------------------------+------------------------------------+
```

## 4. Key Ergonomic Features
- **Live Character Counter:** Displays character usage up to 5,000 max.
- **Automatic Language Pill:** Shows detected language code and name (e.g. `Detected: English (en)`).
- **Native Script Direction:** Automatically renders Urdu and Arabic right-to-left (`RTL`) for natural reading.
- **One-Click Copy:** Streamlit code container provides native one-click clipboard copying.
