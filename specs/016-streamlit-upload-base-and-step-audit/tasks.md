---

description: "Task list for Feature 016: Streamlit File-Upload Base Step & Curriculum Steep-Jump Subdivision Audit"
---

# Tasks: Streamlit File-Upload Base Step & Curriculum Steep-Jump Subdivision Audit

**Input**: Design documents from `/specs/016-streamlit-upload-base-and-step-audit/`  
**Prerequisites**: [plan.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/plan.md), [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/spec.md), [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/research.md), [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/data-model.md), [contracts/upload-base-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/contracts/upload-base-contract.md)

**Organization**: Tasks are grouped by user story (`US1` → `US2` → `US3`) so each subdivision and curriculum alignment increment is independently testable.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`US1`, `US2`, `US3`)

---

## Phase 1: Setup & Renumbering Preparation

**Purpose**: Rename the two existing downstream steps (`23`→`24`, `34`→`35`) and their companion docs before creating the new `23` and `34` base steps.

- [X] T001 Rename `23_modern_pdf_rag.py` → `24_modern_pdf_rag.py`, `docs/23_현대적_마크다운_PDF_RAG.md` → `docs/24_현대적_마크다운_PDF_RAG.md`, `34_web_doc_upload_rag.py` → `35_web_doc_upload_rag.py`, and `docs/34_세션_문서업로드_RAG.md` → `docs/35_세션_문서업로드_RAG.md`, updating their internal stage labels (`24단계`, `35단계`) and `[이전 단계]` pointers

---

## Phase 2: User Story 1 - Streamlit File Upload & Server-Side Save Base Step (Priority: P1) 🎯 MVP

**Goal**: Deliver `34_streamlit_file_upload_base.py` and `docs/34_Streamlit_파일업로드_저장기초.md` so learners practice file selection, metadata inspection, and server byte saving to `outputs/stage34_uploads/` before RAG.

**Independent Test**: Run `uv run pytest tests/test_lab_outputs.py -k "34" -v` and confirm Step 34 uploads/saves bytes to `outputs/stage34_uploads/`, lists saved files, and clears the folder without LLM/vector-store calls.

### Implementation for User Story 1

- [X] T002 [US1] Create `34_streamlit_file_upload_base.py` with `<= 79`-char Korean beginner comments implementing [contracts/upload-base-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/contracts/upload-base-contract.md) and enforcing `SavedUploadMetadata.filename`, `SavedUploadMetadata.size_bytes`, `SavedUploadMetadata.mime_type`, and `SavedUploadMetadata.saved_path` under `outputs/stage34_uploads/` from [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/data-model.md) (depends on T001)
- [X] T003 [P] [US1] Create `docs/34_Streamlit_파일업로드_저장기초.md` with an intro Mermaid diagram and GFM-compliant Korean guide linking `33_Streamlit_PDF_RAG_챗봇.md` → `34` → `35_세션_문서업로드_RAG.md` (depends on T001)
- [X] T004 [US1] Add `AppTest` verification in `tests/test_lab_outputs.py` confirming `34_streamlit_file_upload_base.py` renders `34단계`, saves sanitized bytes to `outputs/stage34_uploads/`, and clears saved files cleanly (depends on T002)

**Checkpoint**: User Story 1 (MVP) Step 34 upload-and-save base app and doc are complete and verified.

---

## Phase 3: User Story 2 - Curriculum-Wide Steep-Jump Audit & `22`→`23` Subdivision (Priority: P2)

**Goal**: Deliver `23_markdown_pdf_base.py` and `docs/23_마크다운_PDF_변환기초.md` bridging `22_pdf_rag.py` and `24_modern_pdf_rag.py` per the `11`–`64` transition audit in `research.md`.

**Independent Test**: Run `uv run python 23_markdown_pdf_base.py` and `uv run pytest tests/test_lab_outputs.py -k "23 or 24" -v` to confirm Step 23 converts PDF to Markdown and previews header-split chunks without Chroma or LLM calls.

### Implementation for User Story 2

- [X] T005 [P] [US2] Create `23_markdown_pdf_base.py` with `<= 79`-char Korean beginner comments demonstrating `pymupdf4llm.to_markdown()` and `split_markdown_with_headers()` chunk inspection per [contracts/upload-base-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/contracts/upload-base-contract.md) (depends on T001)
- [X] T006 [P] [US2] Create `docs/23_마크다운_PDF_변환기초.md` with an intro Mermaid diagram and GFM-compliant Korean guide linking `22_기본_PDF_RAG.md` → `23` → `24_현대적_마크다운_PDF_RAG.md` (depends on T001)
- [X] T007 [US2] Add CLI output verification for `23_markdown_pdf_base.py` and update `23`→`24` / `34`→`35` assertions in `tests/test_lab_outputs.py` (depends on T001, T005)

**Checkpoint**: User Story 2 Step 23 PDF-to-Markdown base app and doc are complete and verified.

---

## Phase 4: User Story 3 - Curriculum Alignment & Automated Verification (Priority: P3)

**Goal**: Update all cross-references across `README.md`, `docs/*.md`, `33_streamlit_rag_chatbot.py`, `42_category_rag_chatbot.py`, and `tests/test_markdown_gfm.py`, then verify full compilation and regression gates.

**Independent Test**: Run `<= 79`-char check, `py_compile`, `tests/test_markdown_gfm.py`, and `uv run pytest -m "not live_llm" -v` with zero failures.

### Implementation & Verification for User Story 3

- [X] T008 [P] [US3] Update stage links and filenames (`23`→`24`, `34`→`35`, plus new `23`, `34` entries) in `README.md` (26 lessons total)
- [X] T009 [P] [US3] Update cross-references in `docs/22_기본_PDF_RAG.md`, `docs/31_Streamlit_웹UI_기초.md`, `docs/33_Streamlit_PDF_RAG_챗봇.md`, `docs/41_영구_카테고리_컬렉션_기초.md`, `33_streamlit_rag_chatbot.py`, and `42_category_rag_chatbot.py`
- [X] T010 [P] [US3] Update `tests/test_markdown_gfm.py` expected `DOC_FILES` count (`26` → `28`) to include the 2 new companion guides
- [X] T011 [US3] Run `<= 79`-char `#` comment check and `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py` per [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/quickstart.md) (depends on T002, T005, T009)
- [X] T012 [US3] Run `uv run pytest -m "not live_llm" -v` across the full repository test suite to confirm `0` failures (depends on T004, T007, T008, T010, T011)

---

## Dependencies & Execution Order

- **Phase 1 (`T001`)** blocks `US1`, `US2`, and `US3` (renames `23`→`24`, `34`→`35` cleanly first).
- **US1 (`T002`–`T004`)** and **US2 (`T005`–`T007`)** can run in parallel after `T001`.
- **US3 (`T008`–`T010`)** can run in parallel, followed by **`T011` → `T012`**.

### Suggested MVP Scope

- **User Story 1 (`T001`–`T004`)**: Delivers `34_streamlit_file_upload_base.py`, its companion lesson doc, and `AppTest` verification.
