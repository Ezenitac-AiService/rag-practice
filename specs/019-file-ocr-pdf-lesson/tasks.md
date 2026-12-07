---

description: "Task list for File-Based Scanned PDF OCR Lesson (019-file-ocr-pdf-lesson)"
---

# Tasks: File-Based Scanned PDF OCR Lesson

**Input**: Design documents from `/specs/019-file-ocr-pdf-lesson/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`US1`, `US2`)
- Exact file paths are included in every task description.

---

## Phase 1: Setup (Shared Prerequisites)

**Purpose**: Confirm local OCR dependencies and sample asset directory before creating new lesson files.

- [x] T001 Verify `pymupdf` and `rapidocr_onnxruntime` availability in `.venv` and inspect `data/samples/` directory

---

## Phase 2: User Story 1 - Run Standalone File-Based OCR Lesson (Priority: P1) 🎯 MVP

**Goal**: Deliver a deterministic 2-page scanned PDF sample on disk and a standalone Step 48 CLI lesson that reads the file, proves standard text extraction returns `0` characters, extracts text via RapidOCR, handles missing/empty edge cases, and explains multilingual OCR limits + Vision LLM guidance (`53_vision_base.py`).

**Independent Test**: Run `uv run python 48_ocr_pdf_parser_base.py` offline and verify exit code `0`, `47단계 → 48단계 → 49단계` banner, `0자` plain-text check per page, OCR lines extracted from both pages, and Korean guidance on multilingual limits + Vision LLM (`53단계`).

- [x] T002 [US1] Generate deterministic 2-page image-only PDF sample per `data-model.md` (`Sample Scanned PDF.Format`, `Sample Scanned PDF.Content`) in `data/samples/sample_scanned.pdf`
- [x] T003 [US1] Create standalone file-based OCR lesson per `data-model.md` (`Step 48 Lesson Script.Flow`, `Step 48 Lesson Script.Constraints`) in `48_ocr_pdf_parser_base.py`
- [x] T004 [US1] Run `uv run python 48_ocr_pdf_parser_base.py` and verify real offline output, missing-file guidance, and `<= 79` char line width in `48_ocr_pdf_parser_base.py`

**Checkpoint**: User Story 1 (`48_ocr_pdf_parser_base.py` + `data/samples/sample_scanned.pdf`) works standalone offline.

---

## Phase 3: User Story 2 - Seamless Curriculum Numbering & Documentation Sync (Priority: P2)

**Goal**: Shift the existing multi-format RAG chatbot from Step 48 to Step 49, create the Step 48 Korean study guide, and synchronize all stage banners, cross-references, `README.md`, and `tests/test_lab_outputs.py`.

**Independent Test**: Run `uv run pytest -m "not live_llm" -v` and confirm Step 48 CLI test, Step 49 Streamlit render test, and `tests/test_markdown_gfm.py` all pass with zero numbering gaps or GFM errors.

- [x] T005 [US2] Rename `48_multiformat_rag_chatbot.py` to `49_multiformat_rag_chatbot.py` (`git mv`) and update its title, comments, and `43~48단계` → `49단계` → `51단계` stage expander in `49_multiformat_rag_chatbot.py`
- [x] T006 [P] [US2] Create Step 48 Korean study guide with Mermaid flow, RapidOCR multilingual limits, and Vision LLM (`53단계`) guidance per `data-model.md` (`Companion Korean Guides & Curriculum Index`) in `docs/48_스캔_PDF_OCR_파싱기초.md`
- [x] T007 [P] [US2] Rename `docs/48_다중포맷_카테고리_RAG_챗봇.md` to `docs/49_다중포맷_카테고리_RAG_챗봇.md` (`git mv`) and update title, Mermaid `43~48단계`, command, and `[r1]` reference in `docs/49_다중포맷_카테고리_RAG_챗봇.md`
- [x] T008 [P] [US2] Update next-step references (`48_스캔_PDF_OCR_파싱기초.md`) in `docs/47_PDF_문서_파싱기초.md` and `[r1]` reference (`49_다중포맷_카테고리_RAG_챗봇.md`) in `docs/51_영문위키_교차언어_기초.md`
- [x] T009 [P] [US2] Update Step 48/49 comments and stage banners in `43_txt_md_parser_base.py`, `47_pdf_parser_base.py`, `51_wine_wiki_base.py`, and `64_voice_rag_chatbot.py`
- [x] T010 [P] [US2] Add Step 48 entry and shift Step 48 → Step 49 entry and link `[r6]` in `README.md`
- [x] T011 [US2] Add `48_ocr_pdf_parser_base.py` CLI assertion and update `49_multiformat_rag_chatbot.py` Streamlit parametrize entry in `tests/test_lab_outputs.py`

**Checkpoint**: All Chapter 4 scripts (`41`–`49`), Korean guides, `README.md`, and test expectations are synchronized.

---

## Phase 4: Polish & Cross-Cutting Verification

**Purpose**: Final syntax, line-length, GFM, and full offline test suite validation per `quickstart.md`.

- [x] T012 Verify `py_compile -W error` and `<= 79` character line limit across all added/modified Python files (`43_txt_md_parser_base.py`, `47_pdf_parser_base.py`, `48_ocr_pdf_parser_base.py`, `49_multiformat_rag_chatbot.py`, `51_wine_wiki_base.py`, `64_voice_rag_chatbot.py`, `tests/test_lab_outputs.py`)
- [x] T013 Run full offline test suite (`uv run pytest -m "not live_llm" -v`) and verify `tests/test_lab_outputs.py` and `tests/test_markdown_gfm.py` pass with zero failures

---

## Dependencies & Execution Order

- **Phase 1 (Setup)**: `T001` completes first.
- **Phase 2 (US1 - MVP)**: `T002` → `T003` → `T004`.
- **Phase 3 (US2)**: `T005`–`T010` can run largely in parallel after `T002`/`T003` finalize Step 48 naming; `T011` depends on `T003` and `T005`.
- **Phase 4 (Polish)**: `T012` → `T013` after all edits complete.

## Parallel Example: User Story 2

```text
T006: docs/48_스캔_PDF_OCR_파싱기초.md
T007: docs/49_다중포맷_카테고리_RAG_챗봇.md
T008: docs/47_PDF_문서_파싱기초.md + docs/51_영문위키_교차언어_기초.md
T009: 43/47/51/64_*.py cross-references
T010: README.md
```

## Implementation Strategy

1. **MVP First**: Complete `T001`–`T004` so `48_ocr_pdf_parser_base.py` runs end-to-end against `data/samples/sample_scanned.pdf`.
2. **Curriculum Sync**: Complete `T005`–`T011` to renumber Step 49 and align docs, `README.md`, and `tests/test_lab_outputs.py`.
3. **Final Gate**: Run `T012`–`T013` standalone to confirm `py_compile`, `<= 79` chars, GFM, and full offline `pytest` pass.
