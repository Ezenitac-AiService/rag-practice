---

description: "Task list for adding beginner-friendly Korean pedagogical comments to Step 23 code"
---

# Tasks: Step 23 Pedagogical Code Comments Enhancement

**Input**: Design documents from `/specs/011-step23-pedagogical-comments/`  
**Prerequisites**: [plan.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/011-step23-pedagogical-comments/plan.md), [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/011-step23-pedagogical-comments/spec.md), [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/011-step23-pedagogical-comments/research.md), [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/011-step23-pedagogical-comments/data-model.md), [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/011-step23-pedagogical-comments/quickstart.md)

**Tests**: Comment-only enhancement; verify zero behavioral regressions using existing `56` automated tests and `-W error` compilation (`FR-004`, `FR-005`).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Belongs to a specific user story (`US1`, `US2`, `US3`) — omitted in Setup and Polish phases

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Confirm baseline tests pass before adding comments.

- [X] T001 Verify baseline tests pass via `uv run pytest tests/test_rag_utils.py -v` in tests/test_rag_utils.py

---

## Phase 2: User Story 1 - Beginner-Friendly Korean Comments in Step 23 Lab Script (Priority: P1) 🎯 MVP

**Goal**: Add plain-Korean inline explanations to all newly added/modified sections of `23_modern_pdf_rag.py` without changing behavior.

**Independent Test**: Read `23_modern_pdf_rag.py` sections `1)` and `2)` and confirm every non-trivial option, comprehension, index conversion, and fallback branch has clear Korean beginner comments.

### Implementation for User Story 1

- [X] T002 [P] [US1] Add plain-Korean inline comments to section `1)` in 23_modern_pdf_rag.py explaining `use_ocr=False`, `page_chunks=True`, `"\n\n".join(...)`, and direct `pymupdf` `Document` loading (`0`-based `page` metadata, avoiding `DeprecationWarning`) per `Annotated Lesson Block` in data-model.md
- [X] T003 [US1] Add plain-Korean inline comments to section `2)` in 23_modern_pdf_rag.py explaining `select_sample_metadata_chunk`, `find_first_table_page_index` (`None` vs `target_idx + 1`), `page_md_chunks` metadata fallback, `format_comparison_excerpt` bounds (`10` lines / `400` chars), and `splitlines()` printing per `Annotated Lesson Block` in data-model.md (depends on T002)

**Checkpoint**: User Story 1 comments complete in `23_modern_pdf_rag.py`.

---

## Phase 3: User Story 2 - Clear Korean Explanations in Shared Comparison Helpers (Priority: P2)

**Goal**: Add detailed beginner-friendly Korean inline comments inside the 3 Step-23 helper methods in `rag_helpers/rag_utils.py`.

**Independent Test**: Inspect `select_sample_metadata_chunk`, `find_first_table_page_index`, and `format_comparison_excerpt` in `rag_helpers/rag_utils.py` and verify every parameter, return shape, branch, and slice boundary is explained in plain Korean.

### Implementation for User Story 2

- [X] T004 [P] [US2] Add plain-Korean inline comments inside `select_sample_metadata_chunk`, `find_first_table_page_index`, and `format_comparison_excerpt` in rag_helpers/rag_utils.py explaining empty-list guard, `enumerate`/tuple return, fast `"|"` pre-check, `0`-based vs `None`, `prefer_table` scan, list slicing (`max_lines`), and `max_chars`/`"..."` truncation per `Annotated Lesson Block` in data-model.md

**Checkpoint**: User Story 2 comments complete in `rag_helpers/rag_utils.py`.

---

## Phase 4: User Story 3 - Comment Clarity in New Unit Tests & Zero Behavior Regression (Priority: P3)

**Goal**: Add concise Korean comments to the 4 new Step-23 unit tests in `tests/test_rag_utils.py` explaining what edge case each test verifies.

**Independent Test**: Inspect the 4 new test functions in `tests/test_rag_utils.py` for Korean explanatory comments.

### Implementation for User Story 3

- [X] T005 [P] [US3] Add concise Korean inline comments to the 4 new Step-23 unit tests in tests/test_rag_utils.py explaining each test scenario and why it matters per `Annotated Lesson Block` in data-model.md

**Checkpoint**: All 3 user stories have beginner-friendly Korean comments.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Verify zero syntax warnings, zero test regressions, and strict comment-only behavioral invariance.

- [X] T006 Run `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py && uv run pytest -v` across repository root, rag_helpers/, and tests/
- [X] T007 Review `git diff` on 23_modern_pdf_rag.py, rag_helpers/rag_utils.py, and tests/test_rag_utils.py to confirm runtime logic, function signatures, and existing docstrings are unchanged per specs/011-step23-pedagogical-comments/quickstart.md

---

## Dependencies & Execution Order

- **Setup (`T001`)** → **Parallel Comment Authoring (`T002`→`T003`, `T004`, `T005` in parallel across the 3 files)** → **Polish (`T006` → `T007`)**.
