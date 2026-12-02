# Data Model & Configuration Schema: Streamlit Layout & Theme

**Feature**: `006-streamlit-4x3-layout`  
**Date**: 2026-12-02

## 1. `.streamlit/config.toml`

```toml
[theme]
baseFontSize = 16
headingFontSizes = ["1.5rem", "1.25rem", "1.1rem"]
paddingTop = "1.5rem"
paddingBottom = "1.5rem"
```

## 2. `st.set_page_config` Policy

- **All 10 Streamlit apps**: `layout="centered"` (~730px max reading width, works on both `1920x1200` full-screen and `960x1200` split-screen).
- **Pure chat apps (`31`, `32`, `33`)**: `initial_sidebar_state="collapsed"`.
- **Workflow apps (`34`, `42`, `44`, `52`, `54`, `63`, `64`)**: `initial_sidebar_state="auto"`.
