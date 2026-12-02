# Phase 0 Research: Minimalist Streamlit Layout & Typography (`1920x1200`)

**Feature**: `006-streamlit-4x3-layout`  
**Date**: 2026-12-02

## 1. Verified Streamlit `1.67.0` Theme Keys (`streamlit config show`)

- `baseFontSize = 16` (`[theme]`-only): Preserves crisp 16px body readability on 24-inch `1920x1200` monitors (~94 PPI).
- `headingFontSizes = ["1.5rem", "1.25rem", "1.1rem"]` (`[theme]`): Shrinks `h1` (`st.title`) from default `3rem` (48px) down to `1.5rem` (24px), recovering vertical above-the-fold space without altering `.py` title strings.
- `paddingTop = "1.5rem"` / `paddingBottom = "1.5rem"` (`[theme]`): Tightens top/bottom page padding cleanly without `.block-container` CSS hacks.

## 2. Per-App Configuration Audit (10 Streamlit Files)

| File | Current `set_page_config` | Target `layout` & `initial_sidebar_state` | Other Structural Adjustment |
| --- | --- | --- | --- |
| `31_streamlit_ui_base.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="collapsed"` | Convert expanded `st.info` to collapsed `st.expander` |
| `32_streamlit_chatbot.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="collapsed"` | Already has collapsed `st.expander` |
| `33_streamlit_rag_chatbot.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="collapsed"` | Already has collapsed `st.expander` |
| `34_web_doc_upload_rag.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="auto"` | Already has collapsed `st.expander` |
| `42_category_rag_chatbot.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="auto"` | Already has collapsed `st.expander` |
| `44_multiformat_rag_chatbot.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="auto"` | Already has collapsed `st.expander` |
| `52_wine_wiki_rag.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="auto"` | Already has collapsed `st.expander` |
| `54_wine_sommelier_vision_rag.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="auto"` | Replace `use_container_width=True` with `width="stretch"` on sidebar `st.image` |
| `63_voice_chatbot.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="auto"` | Already has collapsed `st.expander` |
| `64_voice_rag_chatbot.py` | No `layout`/`sidebar` | `layout="centered"`, `initial_sidebar_state="auto"` | Replace `use_container_width=True` with `width="stretch"` on sidebar `st.image` |
