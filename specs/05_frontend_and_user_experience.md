# Specification 05: Frontend & User Experience

This document details the frontend user interface of the Medical Information Assistant, implemented using Streamlit, detailing the UI layout, state management, and user utility features.

---

## 1. Streamlit UI Layout & Theme

The app (`app.py`) will feature a modern, professional, healthcare-themed user interface.

*   **Page Title:** `Medical Information Assistant (MIA)`
*   **Page Icon:** `🏥`
*   **Layout:** Clean, centered chat layout.
*   **Styling (Custom CSS Injection):** A custom styling block will be injected into Streamlit to customize colors and typography, avoiding standard basic Streamlit styling.
    *   *Primary Accent:* Teal/Blue (`#0D9488` / `#0284C7`)
    *   *Backgrounds:* Soft white/grey in light mode; sleek charcoal in dark mode.
    *   *Font Family:* 'Inter' or 'Outfit' loaded from Google Fonts.

---

## 2. Interactive Features

### A. Symptom Autocomplete & Quick Cards
To help beginners get started, a series of quick-access buttons (cards) will be rendered on the landing screen:
*   `"What should I do for a minor burn?"`
*   `"I have a mild headache and fever. What could it be?"`
*   `"Explain the common side effects of Paracetamol."`
*   `"What are the key lifestyle changes for managing Hypertension?"`

Clicking any of these cards will pre-populate the input field and trigger search immediately.

### B. Chat History (Session State)
*   The application will maintain chat session state using Streamlit's `st.session_state.messages`.
*   Users can have a continuous conversation. Each turn displays the user's message and the assistant's grounded response.
*   A "Clear Chat" button will be provided in the sidebar to reset the session.

---

## 3. Grounded Citations & Sources

To gain user trust and maintain transparency, the source of each piece of retrieved medical information must be visible.

*   **Display Mechanism:** Below each answer, a collapsible section (`st.expander("Show Sources")`) will list the files used to construct the answer.
*   **Information Shown:**
    *   Source File Name (e.g. `diseases/covid.md`)
    *   Section Header (e.g. `## Self-care`)
    *   Snippet: A small quoted snippet of the text chunk.

---

## 4. Response Utilities

To enhance productivity, each assistant message will have the following action buttons:

*   **Copy Response:** Copy the answer text directly to the clipboard. (Implemented using a Javascript click-to-clipboard script run via `streamlit-html` or standard Streamlit components).
*   **Download Report:** Download the current response as a text file (`.txt`) containing the query, the full response, and the sources list.
    ```python
    st.download_button(
        label="Download Response",
        data=full_response_text,
        file_name="mia_medical_report.txt",
        mime="text/plain"
    )
    ```
