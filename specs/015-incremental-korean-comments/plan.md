# Implementation Plan: Incremental Beginner-Friendly Korean Comments Across Curriculum Stages

**Branch**: `015-incremental-korean-comments` | **Date**: 2026-12-03 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/spec.md)  
**Input**: Feature specification from `/specs/015-incremental-korean-comments/spec.md`

## Summary

Apply an evidence-based, incremental Korean commenting standard across all `24` curriculum lesson scripts (`11`–`64`):
1. Build a **Concept First-Appearance Map** (`research.md`) anchored on `32_streamlit_chatbot.py` for Streamlit chat basics and earlier stages (`11`–`31`) for CLI/RAG basics.
2. Enrich `33_streamlit_rag_chatbot.py` first (`US1`, MVP) with Step-32-depth beginner-friendly Korean comments for newly introduced concepts (`@st.cache_resource`, conditional Chroma load/build, `as_retriever`, `st.sidebar`, `st.rerun()`, `@dataclass`, `st.expander`, `st.selectbox`, `st.text_area`, `st.button(..., width="stretch")`, source citation extraction, and RAG Triad self-evaluation) while replacing duplicate Step-32 explanations with concise pointers to `32_streamlit_chatbot.py`.
3. Audit `11`–`32` for missing/redundant explanations and systematically enrich `34`–`64` (`US2`) strictly for newly introduced concepts (e.g., `st.file_uploader`/`UploadedFile.getvalue()` in `34`, `CategoryVectorStore` in `41`–`42`, multi-format parsing in `43`–`44`, Wikipedia snapshot/cross-lingual RAG in `51`–`52`, Vision base64/data URI in `53`–`54`, local Korean TTS/audio playback in `61`–`64`) and intermediate Python idioms (`:=`, `@dataclass`, comprehensions, decorators) on first appearance.
4. Enforce `<= 79`-character comment line wrapping for classroom projector readability and verify zero behavioral regressions via `py_compile` and full offline `pytest`.

## Technical Context

**Language/Version**: Python 3.12 (`uv` environment)  
**Primary Dependencies**: Existing curriculum packages only (zero new dependencies)  
**Storage**: N/A (comment-only edits to `[1-6][0-9]_*.py`)  
**Testing**: Line-width check (`<= 79` chars on `#` comment lines), `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py`, and `uv run pytest -m "not live_llm" -v`  
**Target Platform**: Linux and Windows 10 (`uv` Python 3.12, classroom projector display)  
**Project Type**: Educational RAG curriculum source-comment refinement  
**Performance Goals**: Zero runtime overhead (comments only)  
**Constraints**: Must comply with Constitution `v1.2.0` (English identifiers/docstrings preserved, plain Korean beginner comments, zero functional changes, `<= 79` char comment lines, `32_streamlit_chatbot.py` as canonical Streamlit pointer)  
**Scale/Scope**: `24` curriculum scripts (`11_settings_and_llm.py` through `64_voice_rag_chatbot.py`), prioritizing `33`–`64`

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — Explains unavoidable technical terms and intermediate Python idioms in plain Korean on first appearance without assuming CS background.
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — Grounded in Sweller's Cognitive Load Theory (Worked Examples, Guidance Fading, Redundancy Effect) and PEP 8 projector readability research ([research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/research.md)).
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — Zero behavioral, mock, or workaround changes to lab code.
- **IV. Pragmatic Test-Driven Development (TDD)**: PASS — Automated regression suite + line-width verification confirm zero regressions after comment-only edits.
- **V. Multilingual & Pedagogical Code Standards**: PASS — Keeps English syntax/identifiers intact while adding beginner-friendly Korean comments.

*Post-Phase 1 Re-Check*: All gates remain PASS.

## Project Structure

### Documentation (this feature)

```text
specs/015-incremental-korean-comments/
├── plan.md
├── research.md
├── data-model.md
└── quickstart.md
```

### Source Code (repository root)

```text
11_settings_and_llm.py ... 32_streamlit_chatbot.py    # Audit-only / minor pointer alignment
33_streamlit_rag_chatbot.py                           # MVP: Step-32-depth comments on new Step 33 concepts
34_web_doc_upload_rag.py ... 64_voice_rag_chatbot.py  # Incremental new-concept & idiom comments + pointer cleanup
```

## Complexity Tracking

No Constitution violations or extra architectural complexity introduced.
