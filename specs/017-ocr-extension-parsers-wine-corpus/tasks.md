---

description: "Task list for Feature 017: Step 25 OCR Practice, Per-Extension CLI Parsers & Rich Pre-Collected Wine Corpus"
---

# Tasks: Step 25 OCR Practice, Per-Extension CLI Parsers & Rich Pre-Collected Wine Corpus

**Input**: Design documents from `/specs/017-ocr-extension-parsers-wine-corpus/`  
**Prerequisites**: [plan.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/plan.md), [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/spec.md), [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/research.md), [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/data-model.md), [contracts/stage25-and-4x-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/contracts/stage25-and-4x-contract.md)

**Organization**: Tasks are grouped by user story (`US1` Step 25 OCR → `US2` Stage 4x per-extension CLI → `US3` Stage 5x Wine Corpus) so each increment is independently testable.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`US1`, `US2`, `US3`)

---

## Phase 1: Setup & Dependencies

**Purpose**: Install `rapidocr-onnxruntime` and prepare Stage 4x renaming (`44`→`48`) before creating `43`–`47`.

- [X] T001 Add `rapidocr-onnxruntime` via `uv add rapidocr-onnxruntime` in `pyproject.toml`
- [X] T002 Rename `44_multiformat_rag_chatbot.py` → `48_multiformat_rag_chatbot.py` and `docs/44_다중포맷_카테고리_RAG_챗봇.md` → `docs/48_다중포맷_카테고리_RAG_챗봇.md`, removing combined `43_multiformat_parser_base.py` and `docs/43_다중포맷_문서파싱_기초.md` after extracting per-extension steps

---

## Phase 2: User Story 1 - Step 25 OCR-Enabled PDF & Image Text Extraction Practice (Priority: P1) 🎯 MVP

**Goal**: Deliver `25_ocr_pdf_base.py`, `docs/25_OCR_스캔문서_텍스트추출.md`, and offline CLI test coverage using `rapidocr-onnxruntime`.

**Independent Test**: Run `uv run python 25_ocr_pdf_base.py` and `uv run pytest tests/test_lab_outputs.py -k "25" -v` offline with 0 failures.

### Implementation for User Story 1

- [X] T003 [US1] Create `25_ocr_pdf_base.py` with `<= 79`-char Korean beginner comments implementing [contracts/stage25-and-4x-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/contracts/stage25-and-4x-contract.md) using `pymupdf` image-PDF rendering + `RapidOCR` text extraction (depends on T001)
- [X] T004 [P] [US1] Create `docs/25_OCR_스캔문서_텍스트추출.md` with an intro Mermaid diagram and GFM-compliant Korean guide linking `24_현대적_마크다운_PDF_RAG.md` → `25` → `31_Streamlit_웹UI_기초.md`
- [X] T005 [US1] Add offline CLI verification for `25_ocr_pdf_base.py` in `tests/test_lab_outputs.py` (depends on T003)

**Checkpoint**: User Story 1 (MVP) Step 25 OCR practice and test verified offline.

---

## Phase 3: User Story 2 - Per-Extension Non-Streamlit CLI Parsing Steps in Stage 4x (Priority: P2)

**Goal**: Deliver 5 standalone non-Streamlit CLI parser scripts (`43`–`47`) and their 5 companion `docs/*.md` guides, updating `48_multiformat_rag_chatbot.py` and tests.

**Independent Test**: Run `43`–`47` CLI scripts and `uv run pytest tests/test_lab_outputs.py -k "43 or 44 or 45 or 46 or 47 or 48" -v` offline.

### Implementation for User Story 2

- [X] T006 [P] [US2] Create `43_txt_md_parser_base.py`, `44_html_parser_base.py`, `45_pptx_parser_base.py`, `46_xlsx_parser_base.py`, and `47_pdf_parser_base.py` with `<= 79`-char Korean comments per [contracts/stage25-and-4x-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/contracts/stage25-and-4x-contract.md) (depends on T002)
- [X] T007 [P] [US2] Create companion `docs/43_텍스트_마크다운_파싱기초.md`, `docs/44_HTML_웹문서_파싱기초.md`, `docs/45_PPT_PPTX_발표자료_파싱기초.md`, `docs/46_엑셀_XLSX_표파싱기초.md`, and `docs/47_PDF_문서_파싱기초.md` with intro Mermaid diagrams and GFM-safe links (depends on T002)
- [X] T008 [US2] Update `tests/test_lab_outputs.py` to test `43`–`47` CLI outputs and `48_multiformat_rag_chatbot.py` (`48단계`) (depends on T002, T006)

**Checkpoint**: User Story 2 Stage 4x per-extension CLI steps complete and verified.

---

## Phase 4: User Story 3 - Expanded Pre-Collected Wine Knowledge Corpus for Stage 5x (Priority: P3)

**Goal**: Expand `DEFAULT_WINE_TOPICS` in `rag_helpers/wine_wiki.py` and refresh `data/wine_wiki_articles.json` to `35`–`45` articles, verified by tests.

**Independent Test**: Verify `len(load_wine_wiki_snapshot("data/wine_wiki_articles.json")) >= 35` and `uv run pytest tests/test_wine_wiki.py tests/test_rag_grounding.py -m "not live_llm" -v`.

### Implementation for User Story 3

- [X] T009 [US3] Expand `DEFAULT_WINE_TOPICS` in `rag_helpers/wine_wiki.py` (`35`–`45` wine varieties, regions, styles, tasting/pairing topics) and refresh `data/wine_wiki_articles.json` enforcing `WineWikiSnapshotCorpus.articles` (`>= 35` articles) from [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/data-model.md)
- [X] T010 [US3] Add a `>= 35` pre-collected article count assertion in `tests/test_wine_wiki.py` (depends on T009)

**Checkpoint**: User Story 3 expanded Wine Wiki corpus bundled and verified offline.

---

## Phase 5: Polish & Cross-Curriculum Alignment

**Purpose**: Update `README.md`, cross-references, and GFM doc count, then verify `<= 79`-char comments, `py_compile`, and full `pytest`.

- [X] T011 [P] Update `README.md` roadmap entries for `25`, `43`–`48` (30 lessons total)
- [X] T012 [P] Update cross-references in `docs/24_현대적_마크다운_PDF_RAG.md`, `docs/42_카테고리_영구_RAG_챗봇.md`, `docs/48_다중포맷_카테고리_RAG_챗봇.md`, `docs/51_영문위키_교차언어_기초.md`, `48_multiformat_rag_chatbot.py`, and `64_voice_rag_chatbot.py`
- [X] T013 [P] Update `tests/test_markdown_gfm.py` expected `DOC_FILES` count (`28` → `33`)
- [X] T014 Run `<= 79`-char `#` comment check and `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py` per [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/quickstart.md) (depends on T003, T006, T009, T012)
- [X] T015 Run `uv run pytest -m "not live_llm" -v` across the full repository test suite to confirm `0` failures (depends on T005, T008, T010, T011, T013, T014)

---

## Dependencies & Execution Order

- **Phase 1 (`T001`, `T002`)** → enables **US1 (`T003`–`T005`)** and **US2 (`T006`–`T008`)** in parallel.
- **US3 (`T009`–`T010`)** has no dependency on `US1`/`US2` and can run in parallel.
- **Polish (`T011`–`T013`)** runs in parallel, followed by **`T014` → `T015`**.
