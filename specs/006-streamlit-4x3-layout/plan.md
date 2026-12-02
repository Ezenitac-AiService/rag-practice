# Implementation Plan: Minimalist Streamlit Layout & Typography for 24-Inch (1920x1200) Displays

**Branch**: `006-streamlit-4x3-layout` | **Date**: 2026-12-02 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/006-streamlit-4x3-layout/spec.md)

## Summary

Create a native `.streamlit/config.toml` (`baseFontSize = 16`, compact `headingFontSizes = ["1.5rem", "1.25rem", "1.1rem"]`, compact `paddingTop`/`paddingBottom = "1.5rem"`) and update all 10 Streamlit lesson scripts (`31`–`64`) to use `layout="centered"`, `initial_sidebar_state="collapsed"` (`31`–`33`) or `"auto"` (`34`–`64`), collapsed step-guide disclosure on `31`, and `width="stretch"` on sidebar images (`54`, `64`), while preserving 70-column projector line widths.

## Technical Context

**Language/Version**: Python 3.12 (`streamlit>=1.67.0`)  
**Primary Dependencies**: Existing `streamlit>=1.67.0` (no new packages)  
**Storage**: `.streamlit/config.toml` + 10 existing Streamlit `.py` files  
**Testing**: `streamlit config show`, layout/deprecation assertion script, 70-column display-width check, `py_compile -W error`, `uv run pytest -v`  
**Target Platform**: `24-inch 1920x1200` trainee monitors (full & split-screen) + `1600x1200` projector source legibility  
**Constraints**: Zero custom CSS, zero `use_container_width`, <= 70 display columns in all edited `.py` files

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — Keeps `31` minimal and improves above-the-fold ergonomics.
- **II. Evidence-Based Decisions**: PASS — Verified all theme keys via `streamlit config show` and audited `54`/`64` `st.image` placement.
- **III. Authentic Implementation**: PASS — Native Streamlit config/layout only.
- **IV. Pragmatic TDD**: PASS — Automated config/layout/width/`py_compile`/`pytest` checks.
- **V. Multilingual Standards**: PASS — Preserves Korean UI/comments and English identifiers.

## Implementation Phases

1. **Phase 1 — `.streamlit/config.toml`**: Create `.streamlit/config.toml` with native `[theme]` typography & spacing.
2. **Phase 2 — Pure Chat Apps (`31`, `32`, `33`)**: Set `layout="centered"`, `initial_sidebar_state="collapsed"`, and collapse `31`'s top step guide into `st.expander(..., expanded=False)`.
3. **Phase 3 — Workflow & Multimodal Apps (`34`, `42`, `44`, `52`, `54`, `63`, `64`)**: Set `layout="centered"`, `initial_sidebar_state="auto"`, and replace `use_container_width=True` with `width="stretch"` in `54` and `64`.
4. **Phase 4 — Verification**: Run `quickstart.md` checks, 70-column check, `py_compile -W error`, and `uv run pytest -v`.
