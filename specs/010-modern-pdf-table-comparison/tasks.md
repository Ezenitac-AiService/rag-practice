---

description: "Task list for Step 23 table-page & metadata comparison output and warning cleanup"
---

# Tasks: Step 23 Table-Page & Metadata Comparison Output

**Input**: Design documents from `/specs/010-modern-pdf-table-comparison/`  
**Prerequisites**: [plan.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/plan.md), [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/spec.md), [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/research.md), [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/data-model.md), [comparison-output-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/contracts/comparison-output-contract.md), [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/quickstart.md)

**Tests**: Automated TDD tests are required per Constitution Principle IV (`FR-007`) for the reusable helper functions added to `rag_helpers/rag_utils.py`.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Belongs to a specific user story (`US1`, `US2`, `US3`) — omitted in Setup, Foundational, and Polish phases

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Verify baseline tests pass before adding new TDD tests.

- [X] T001 Verify baseline helper tests pass via `uv run pytest tests/test_rag_utils.py tests/test_markdown_gfm.py -v` in tests/test_rag_utils.py

---

## Phase 2: Foundational (TDD Gate — Helper Tests)

**Purpose**: Write failing tests for metadata selection, table-page detection, bounded excerpt formatting, and fallback behavior before implementing helpers.

**⚠️ CRITICAL**: No `rag_helpers/rag_utils.py` or `23_modern_pdf_rag.py` implementation edits may begin until `T003` confirms Red failure.

- [X] T002 Add unit tests in tests/test_rag_utils.py for `select_sample_metadata_chunk`, `find_first_table_page_index`, and `format_comparison_excerpt` covering non-empty heading selection, table-page detection, `<= 10` lines / `<= 400` chars truncation (`...`), and no-table / all-empty-metadata fallbacks per [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/data-model.md)
- [X] T003 Run `uv run pytest tests/test_rag_utils.py -v` in tests/test_rag_utils.py to confirm Red failure before helper implementation

**Checkpoint**: Foundation ready — TDD Red confirmed; helper and script implementation can proceed.

---

## Phase 3: User Story 1 - Meaningful Header Metadata Visibility (Priority: P1) 🎯 MVP

**Goal**: Display a representative chunk with non-empty `h1`/`h2`/`h3` metadata instead of an unheaded `{}` cover chunk.

**Independent Test**: Run `select_sample_metadata_chunk` tests and `23_modern_pdf_rag.py` to confirm section `2)` prints non-empty heading metadata.

### Implementation for User Story 1

- [X] T004 [US1] Implement `select_sample_metadata_chunk` in rag_helpers/rag_utils.py enforcing `Sample Metadata Selection.sample_chunk` and `Sample Metadata Selection.sample_chunk_index` from data-model.md
- [X] T005 [US1] Update section `2)` in 23_modern_pdf_rag.py to select and print the representative non-empty heading metadata chunk via `ru.select_sample_metadata_chunk` (depends on T004)

**Checkpoint**: User Story 1 is independently functional and verified.

---

## Phase 4: User Story 2 - Side-by-Side Table-Page Comparison (Priority: P2)

**Goal**: Automatically locate a table-containing PDF page and print bounded (`<= 10` lines / `<= 400` chars) side-by-side excerpts of Lesson 22 plain text vs Lesson 23 Markdown table structure.

**Independent Test**: Run `find_first_table_page_index` / `format_comparison_excerpt` tests and inspect `23_modern_pdf_rag.py` section `2)` output on `전자정부웹사이트UIUX가이드라인.pdf`.

### Implementation for User Story 2

- [X] T006 [US2] Implement `find_first_table_page_index` and `format_comparison_excerpt` in rag_helpers/rag_utils.py enforcing `Table Page Candidate.page_index`, `Table Page Candidate.has_table`, `Table Page Candidate.fallback_index`, `Comparison Sample Pair.baseline_excerpt`, and `Comparison Sample Pair.modern_excerpt` from data-model.md
- [X] T007 [US2] Update 23_modern_pdf_rag.py to extract per-page Markdown via `pdf_doc.to_markdown(page_chunks=True, use_ocr=False)` and print the paired table-page comparison enforcing `Comparison Sample Pair.page_number_display`, `Comparison Sample Pair.baseline_metadata`, and `Comparison Sample Pair.modern_metadata` from data-model.md (depends on T006)

**Checkpoint**: User Stories 1 AND 2 both work cleanly and independently.

---

## Phase 5: User Story 3 - Clean Learner Console, Docs Sync & Graceful Fallback (Priority: P3)

**Goal**: Eliminate `RapidOCR is missing` and `langchain-community` `DeprecationWarning` banners on learner terminals, handle no-table/no-heading fallback gracefully, and synchronize Lesson 23 docs.

**Independent Test**: Run `uv run python -W default 23_modern_pdf_rag.py` (0 OCR/deprecation warnings) and `uv run pytest tests/test_markdown_gfm.py -v`.

### Implementation for User Story 3

- [X] T008 [US3] Replace deprecated `langchain_community.document_loaders.PyMuPDFLoader` in 23_modern_pdf_rag.py with direct warning-free `pymupdf` page loading (`langchain_core.documents.Document`) and verify graceful Korean fallback when no table page exists
- [X] T009 [P] [US3] Update practice verification notes in docs/23_현대적_마크다운_PDF_RAG.md to reflect table-page and heading-metadata comparison output while preserving its introduction Mermaid diagram and `## 개념 설명` ASCII block

**Checkpoint**: All 3 user stories satisfy clean terminal output, fallback safety, and doc alignment.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final full-suite compile, pytest regression, and live end-to-end validation per [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/quickstart.md).

- [X] T010 Run full compile and test regression `uv run python -W error -m py_compile [1-6][0-9]_*.py && uv run pytest -v` across repository root and tests/
- [X] T011 Run `uv run python 23_modern_pdf_rag.py` end-to-end and verify `0` `RapidOCR is missing` warnings, `0` `DeprecationWarning` banners, non-empty heading metadata, bounded table-page comparison, and working RAG Q&A per specs/010-modern-pdf-table-comparison/quickstart.md

---

## Dependencies & Execution Order

- **Setup (`T001`)** → **Foundational TDD Gate (`T002` → `T003`)** → **US1 (`T004` → `T005`)** → **US2 (`T006` → `T007`)** → **US3 (`T008`, `T009` in parallel)** → **Polish (`T010` → `T011`)**.
