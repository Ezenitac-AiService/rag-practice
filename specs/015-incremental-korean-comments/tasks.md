---

description: "Task list for Feature 015: Incremental Beginner-Friendly Korean Comments Across Curriculum Stages"
---

# Tasks: Incremental Beginner-Friendly Korean Comments Across Curriculum Stages

**Input**: Design documents from `/specs/015-incremental-korean-comments/`  
**Prerequisites**: [plan.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/plan.md), [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/spec.md), [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/research.md), [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/data-model.md)

**Organization**: Tasks are grouped by user story (`US1` → `US2` → `US3`) so Step 33 (MVP) can be delivered and verified first, followed by incremental stage groups (`34`–`64` and `11`–`32` audit).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`US1`, `US2`, `US3`)

---

## Phase 1: Setup & Baseline Audit

**Purpose**: Establish baseline comment line-width and inspect `11`–`32` against the Concept First-Appearance Map.

- [X] T001 Audit `11_settings_and_llm.py` through `32_streamlit_chatbot.py` against [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/research.md) for any missing first-appearance explanations, redundant duplicates, or `#` lines exceeding `79` characters per [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/data-model.md) (`CommentLineConstraint`)

---

## Phase 2: User Story 1 - Detailed First-Appearance Korean Comments for Step 33 New Concepts (Priority: P1) 🎯 MVP

**Goal**: Enrich `33_streamlit_rag_chatbot.py` with Step-32-depth plain-Korean comments on newly introduced concepts while replacing duplicate Step-32 explanations with concise pointers to `32_streamlit_chatbot.py`.

**Independent Test**: Inspect `33_streamlit_rag_chatbot.py` comments against `32_streamlit_chatbot.py`, verify `<= 79`-character comment lines, and run `uv run pytest tests/test_lab_outputs.py -k "33" -v`.

### Implementation for User Story 1

- [X] T002 [US1] Enrich `33_streamlit_rag_chatbot.py` with beginner-friendly Korean comments (`<= 79` chars/line) explaining `@st.cache_resource`, conditional Chroma load/build, `as_retriever`, `st.sidebar` & `st.rerun()`, `@dataclass`, `st.expander`, `st.selectbox`, `st.text_area`, `st.button(..., width="stretch")`, source citation extraction, and RAG Triad self-evaluation while citing `32_streamlit_chatbot.py` / `23_modern_pdf_rag.py` for earlier concepts per [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/data-model.md) (`ConceptFirstAppearance.first_stage_file`, `ConceptFirstAppearance.explanation_depth`, `CommentLineConstraint`) (depends on T001)
- [X] T003 [US1] Run `uv run pytest tests/test_lab_outputs.py -k "33" -v` and verify Step 33 passes with zero regressions (depends on T002)

**Checkpoint**: User Story 1 (MVP) Step 33 incremental Korean commentary complete and verified.

---

## Phase 3: User Story 2 - Curriculum-Wide Incremental Commentary Principle Across All Stages (Priority: P2)

**Goal**: Apply the same first-appearance-detailed / pointer-for-duplicates / `<= 79`-char commenting standard across Stages `34`–`64` and resolve any gaps found in `11`–`32`.

**Independent Test**: Inspect Stages `11`–`64` against [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/research.md) and confirm `0` comment lines exceed `79` characters.

### Implementation for User Story 2

- [X] T004 [P] [US2] Enrich `34_web_doc_upload_rag.py` (`st.file_uploader`, `UploadedFile`, `getvalue()`, `parse_uploaded_bytes`, session FAISS limits) and `41_category_store_base.py` / `42_category_rag_chatbot.py` (`CategoryVectorStore`, collection isolation, idempotent re-upload) with first-appearance Korean comments (`<= 79` chars/line) and concise pointers to `32_streamlit_chatbot.py` / `33_streamlit_rag_chatbot.py`
- [X] T005 [P] [US2] Enrich `43_multiformat_parser_base.py` / `44_multiformat_rag_chatbot.py` (6-format parsing, legacy `.ppt` guidance, `accept_multiple_files=True`) and `51_wine_wiki_base.py` / `52_wine_wiki_rag.py` (Wikipedia snapshot, cross-lingual retrieval, `st.status`) with first-appearance Korean comments (`<= 79` chars/line) and earlier-stage pointers
- [X] T006 [P] [US2] Enrich `53_vision_base.py` / `54_wine_sommelier_vision_rag.py` (Vision call, image resize/data URI, `st.image`, image+RAG fusion) and `61_local_korean_tts_base.py` / `62_local_korean_tts.py` / `63_voice_chatbot.py` / `64_voice_rag_chatbot.py` (local Korean TTS, WAV bytes, `st.audio`, `st.toggle`/voice+RAG integration) with first-appearance Korean comments (`<= 79` chars/line) and earlier-stage pointers
- [X] T007 [US2] Apply any minor pointer or `<= 79`-char comment-wrapping fixes identified in `11_settings_and_llm.py` through `32_streamlit_chatbot.py` during `T001` (depends on T001)

**Checkpoint**: User Story 2 incremental Korean commentary applied across all `24` lesson scripts (`11`–`64`).

---

## Phase 4: User Story 3 - Zero Behavioral Regression & Comment-Only Safety (Priority: P3)

**Goal**: Verify all `24` lesson scripts compile cleanly, satisfy the `<= 79`-character comment rule, and pass the full offline test suite with zero regressions.

**Independent Test**: Run quickstart validation commands (`<= 79` char check, `py_compile`, and `uv run pytest -m "not live_llm" -v`).

### Verification for User Story 3

- [X] T008 [US3] Run the `#`-comment line-length check (`<= 79` chars across `[1-6][0-9]_*.py`) per [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/015-incremental-korean-comments/quickstart.md) and fix any lines over `79` characters (depends on T002, T004, T005, T006, T007)
- [X] T009 [US3] Run `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py` to confirm strict syntax/bytecode compilation across all scripts (depends on T008)
- [X] T010 [US3] Run `uv run pytest -m "not live_llm" -v` across the full repository test suite to confirm `0` failures and `0` behavioral regressions (depends on T009)

---

## Dependencies & Execution Order

- **Phase 1 (`T001`)** → **US1 (`T002` → `T003`)** & **US2 (`T004`, `T005`, `T006`, `T007`)**
- **US2 (`T004`, `T005`, `T006`)** touch disjoint file sets and can run in parallel (`[P]`).
- **US3 (`T008` → `T009` → `T010`)** runs after all comment edits complete.

### Parallel Example

```bash
# Enrich Stages 34-42, 43-52, and 53-64 in parallel:
T004: 34_web_doc_upload_rag.py, 41_category_store_base.py, 42_category_rag_chatbot.py
T005: 43_multiformat_parser_base.py, 44_multiformat_rag_chatbot.py, 51_wine_wiki_base.py, 52_wine_wiki_rag.py
T006: 53_vision_base.py, 54_wine_sommelier_vision_rag.py, 61..64_*.py
```

### Suggested MVP Scope

- **User Story 1 (`T001`–`T003`)**: Delivers Step-32-depth incremental Korean commentary on `33_streamlit_rag_chatbot.py` with zero regressions.
