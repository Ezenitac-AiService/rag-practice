---

description: "Task list for 70-column projector-friendly formatting across 50 teaching files"
---

# Tasks: Projector-Friendly 70-Column Line Width Formatting

**Input**: Design documents from `/specs/005-projector-line-width/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

**Organization**: Tasks are grouped by user story (`US1` Markdown docs, `US2` Python lesson scripts) and category batches for clean parallel execution.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: User story label (`US1`, `US2`)

---

## Phase 1: User Story 1 - Markdown Teaching Guides <= 70 Columns (Priority: P1) 🎯 MVP

**Goal**: Reformat `README.md` and all 25 `docs/*.md` files to <= 70 display columns per `data-model.md` rules without breaking links or 8-section guide structure.

**Independent Test**: Run `quickstart.md` width checker on `README.md` and `docs/*.md` (`0` non-exempt violations), link check (`0` broken links), 8-section check (`24/24` pass), and `.py` ref check (`0` bad refs).

- [x] T001 [P] [US1] Reformat `README.md` to <= 70 display columns (wrap prose, wrap `uv add` with `\`, convert wide folder/env/roadmap tables into structured <= 70-col lists while preserving all `docs/` links)
- [x] T002 [P] [US1] Reformat `docs/00_설치와_환경점검.md` and 10s guides (`docs/11_*.md`–`docs/15_*.md`) to <= 70 display columns (wrap prose/ASCII diagrams, convert wide tables to <= 70-col blocks)
- [x] T003 [P] [US1] Reformat 20s & 30s guides (`docs/21_*.md`–`docs/23_*.md`, `docs/31_*.md`–`docs/34_*.md`) to <= 70 display columns
- [x] T004 [P] [US1] Reformat 40s & 50s guides (`docs/41_*.md`–`docs/44_*.md`, `docs/51_*.md`–`docs/54_*.md`) to <= 70 display columns
- [x] T005 [P] [US1] Reformat 60s guides (`docs/61_*.md`–`docs/64_*.md`) to <= 70 display columns

**Checkpoint**: All 26 Markdown files pass 70-column display width and all link/structure checks.

---

## Phase 2: User Story 2 - Python Lesson Scripts <= 70 Columns (Priority: P2)

**Goal**: Wrap comments, `# ===...` dividers (to 70 cols), docstrings, and long strings/calls in all 24 `[1-6][0-9]_*.py` files to <= 70 display columns without changing runtime behavior.

**Independent Test**: Run `quickstart.md` width checker on `[1-6][0-9]_*.py` (`0` violations) and `uv run python -m py_compile [1-6][0-9]_*.py`.

- [x] T006 [P] [US2] Reformat 10s & 20s lesson scripts (`11_*.py`–`15_*.py`, `21_*.py`–`23_*.py`) to <= 70 display columns
- [x] T007 [P] [US2] Reformat 30s & 40s lesson scripts (`31_*.py`–`34_*.py`, `41_*.py`–`44_*.py`) to <= 70 display columns
- [x] T008 [P] [US2] Reformat 50s & 60s lesson scripts (`51_*.py`–`54_*.py`, `61_*.py`–`64_*.py`) to <= 70 display columns

**Checkpoint**: All 24 Python lesson scripts fit <= 70 display columns and compile cleanly.

---

## Phase 3: Polish & Cross-Cutting Verification

**Purpose**: Verify zero width violations and zero regressions across all 50 files and 45 tests.

- [x] T009 Run `quickstart.md` 70-column display-width checker across all 50 files (`0` non-exempt violations)
- [x] T010 Run `py_compile` on `[1-6][0-9]_*.py`, Markdown link/8-section/`.py`-ref checks on `README.md` + `docs/*.md`, and `uv run pytest -v` (`45 passed`)

---

## Dependencies & Execution Order

- **T001–T005 (`US1`)** and **T006–T008 (`US2`)** are file-disjoint and can run in parallel, followed by **T009–T010** verification.
