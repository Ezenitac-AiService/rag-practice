---

description: "Task list for Empty-Page PDF OCR Fallback and Vision LLM Guidance in Step 49 (020-pdf-ocr-fallback-guidance)"
---

# Tasks: Empty-Page PDF OCR Fallback and Vision LLM Guidance in Step 49

**Input**: Design documents from `/specs/020-pdf-ocr-fallback-guidance/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

**Organization**: Tasks are grouped by user story with TDD-first test tasks for the shared parser module.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`US1`, `US2`)
- Exact file paths are included in every task description.

---

## Phase 1: Setup (Shared Prerequisites)

**Purpose**: Confirm scanned PDF fixture and test suite baseline before TDD edits.

- [x] T001 Verify `data/samples/sample_scanned.pdf` exists and `tests/test_document_parsers.py` runs cleanly as baseline

---

## Phase 2: User Story 1 - Automatic OCR Fallback for Empty PDF Pages (Priority: P1) 🎯 MVP

**Goal**: Add lazy empty-page local OCR fallback (`RapidOCR`) to `_parse_pdf()` so image-only and mixed PDFs extract searchable chunks while digital-text pages skip OCR.

**Independent Test**: Run `uv run pytest tests/test_document_parsers.py -v` and verify scanned PDF (`data/samples/sample_scanned.pdf`), mixed digital+scanned PDF, and blank PDF cases all pass with zero mocks on parser behavior.

### Tests for User Story 1 (TDD First) ⚠️

> **NOTE: Write these tests FIRST and confirm they FAIL before modifying `rag_helpers/document_parsers.py`.**

- [x] T002 [US1] Add failing tests for scanned PDF (`data/samples/sample_scanned.pdf`), mixed digital+scanned PDF (digital pages skip OCR), and blank image-only PDF handling in `tests/test_document_parsers.py`
- [x] T003 [US1] Run `uv run pytest tests/test_document_parsers.py -v` and confirm the new scanned/mixed PDF tests fail before implementation

### Implementation for User Story 1

- [x] T004 [US1] Implement lazy empty-page `RapidOCR` fallback and blank-page skip per `data-model.md` (`PDF Page Extraction Path.Per-Page Routing`, `PDF Page Extraction Path.Blank-Document Handling`) in `rag_helpers/document_parsers.py`
- [x] T005 [US1] Run `uv run pytest tests/test_document_parsers.py -v` and verify all parser tests pass

**Checkpoint**: User Story 1 (`rag_helpers/document_parsers.py::_parse_pdf`) is TDD-verified and working.

---

## Phase 3: User Story 2 - Pedagogical Comments & Vision LLM Forward Guidance (Priority: P2)

**Goal**: Document empty-page OCR fallback and comment-only Vision LLM forward guidance (`53단계`, no Vision LLM code) across parser comments, Step 49 UI, and `docs/49_다중포맷_카테고리_RAG_챗봇.md`.

**Independent Test**: Inspect `rag_helpers/document_parsers.py`, `49_multiformat_rag_chatbot.py`, and `docs/49_다중포맷_카테고리_RAG_챗봇.md`, and run `tests/test_markdown_gfm.py` and `tests/test_lab_outputs.py`.

- [x] T006 [US2] Add beginner-friendly Korean comments explaining empty-page OCR fallback and comment-only Vision LLM (`53단계`) forward note per `data-model.md` (`Pedagogical Fallback Annotation.Code Comments`) in `rag_helpers/document_parsers.py`
- [x] T007 [P] [US2] Update Step 49 stage expander and `parse_uploaded_bytes` comments with empty-page OCR fallback and Vision LLM (`53단계`) note per `data-model.md` (`Pedagogical Fallback Annotation.UI & Study Guide`) in `49_multiformat_rag_chatbot.py`
- [x] T008 [P] [US2] Update Step 49 Korean study guide with empty-page OCR fallback and Step 53 Vision LLM note per `data-model.md` (`Pedagogical Fallback Annotation.UI & Study Guide`) in `docs/49_다중포맷_카테고리_RAG_챗봇.md`

**Checkpoint**: Code comments, Step 49 UI, and Korean guide are synchronized without introducing Vision LLM code.

---

## Phase 4: Polish & Cross-Cutting Verification

**Purpose**: Final syntax, line-width, GFM, and full offline test suite verification per `quickstart.md`.

- [x] T009 Verify `py_compile -W error` across modified Python files (`rag_helpers/document_parsers.py`, `49_multiformat_rag_chatbot.py`, `tests/test_document_parsers.py`) and `<= 79` char line limit in `49_multiformat_rag_chatbot.py`
- [x] T010 Run full offline test suite (`uv run pytest -m "not live_llm" -v`) and verify `tests/test_document_parsers.py`, `tests/test_lab_outputs.py`, and `tests/test_markdown_gfm.py` pass with zero failures

---

## Dependencies & Execution Order

- **Phase 1**: `T001` baseline check.
- **Phase 2 (US1 - MVP)**: `T002` → `T003` (Red) → `T004` → `T005` (Green).
- **Phase 3 (US2)**: `T006` (same file as `T004`, can be authored together or sequentially after `T004`), `T007` and `T008` in parallel `[P]`.
- **Phase 4**: `T009` → `T010` after all edits complete.
