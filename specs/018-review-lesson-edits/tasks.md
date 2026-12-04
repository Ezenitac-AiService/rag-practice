---

description: "Task list for curriculum lesson edit triage and disposition"
---

# Tasks: Curriculum Lesson Edit Triage and Disposition

**Input**: Design documents from `/specs/018-review-lesson-edits/`

**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

**Tests**: Existing automated test assertions in `tests/test_lab_outputs.py` and `tests/test_markdown_gfm.py` are updated and executed to verify `FR-007`.

**Organization**: Tasks are grouped by user story (`US1`, `US2`, `US3`) to enable independent verification and incremental application.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`[US1]`, `[US2]`, `[US3]`)
- Every task includes exact repository-relative file paths.

## Phase 1: Setup (Workspace Baseline & Isolation)

**Purpose**: Confirm the pre-triage workspace state and protect out-of-scope tooling files before any lesson edits are applied.

- [X] T001 Verify unmodified baseline and record exact paths of the 20 out-of-scope tooling files (`.agents/skills/speckit-*/SKILL.md`, `.specify/*`) per `FR-008` in `specs/018-review-lesson-edits/data-model.md`
- [X] T002 [P] Confirm clean diff visibility via `git diff HEAD -- 35_web_doc_upload_rag.py 41_category_store_base.py` before applying dispositions

---

## Phase 2: Foundational (Maintainer Approval Gate)

**Purpose**: Enforce `FR-006` so no lesson file is modified or reverted until the maintainer approves the triage matrix.

**⚠️ CRITICAL**: No User Story implementation edits (`T004` onward) may run until `T003` is approved.

- [X] T003 Obtain explicit maintainer approval for each `Change Hunk` and `Triage Disposition` (`H-35-01`, `H-41-01`, `H-41-02`, `H-41-03`, `H-41-SYNC-DOC`, `H-41-SYNC-TEST`) in `specs/018-review-lesson-edits/data-model.md`

**Checkpoint**: Maintainer approval recorded; disposition edits can now proceed.

---

## Phase 3: User Story 1 - Inventory and Classify Classroom Modifications (Priority: P1) 🎯 MVP

**Goal**: Finalize 100% hunk inventory/classification and apply the clean `Keep with Correction` disposition for Stage 35.

**Independent Test**: Verify `specs/018-review-lesson-edits/data-model.md` accounts for 100% of `Modified File` and `Change Hunk` items, and `35_web_doc_upload_rag.py` compiles cleanly with `*_35` session keys and aligned indentation.

### Implementation for User Story 1

- [X] T004 [US1] Verify 100% coverage of `Modified File` and `Change Hunk` entries (`H-35-01`, `H-41-01`..`H-41-03`) against current `git diff` in `specs/018-review-lesson-edits/data-model.md`
- [X] T005 [P] [US1] Apply `H-35-01` (`Keep with Correction`) by retaining `session_vectorstore_35`, `session_files_35`, and `messages_stage35` while fixing continuation indentation on `parsed.chunks,` (`L115`) in `35_web_doc_upload_rag.py`

**Checkpoint**: User Story 1 complete — Stage 35 is clean and verified independently.

---

## Phase 4: User Story 2 - Validate Kept Changes Against Curriculum Quality Standards (Priority: P2)

**Goal**: Apply partial `Revert` and `Keep with Correction` dispositions to Stage 41 so kept classroom improvements satisfy projector `<= 79`-char width, plain-Korean comments, and consistent formatting.

**Independent Test**: Run `41_category_store_base.py` and verify `0` lines exceed `79` characters, docstrings/blank lines match baseline, and multi-document/multi-chunk output executes cleanly.

### Implementation for User Story 2

- [X] T006 [US2] Revert `H-41-01` (collapsed single-line docstrings at `L1` and `L58`) and `H-41-02` (unsubstantiated extra blank lines) to the `HEAD` baseline per `specs/018-review-lesson-edits/data-model.md` in `41_category_store_base.py`
- [X] T007 [US2] Apply `H-41-03` (`Keep with Correction`) by wrapping `L137` (`98` chars) to `<= 79` chars, removing inside-parenthesis/trailing spaces in `print( f"..." )` (`L121-122`), aligning bullet indentation (`L146`, `L151`), and updating the `[이전 단계] 34단계` -> `35단계` banner reference (`L21`) per `specs/018-review-lesson-edits/data-model.md` in `41_category_store_base.py`
- [X] T008 [US2] Verify `0` lines exceed `79` characters and `py_compile -W error` passes for both `35_web_doc_upload_rag.py` and `41_category_store_base.py`

**Checkpoint**: User Story 2 complete — both lesson scripts pass projector readability and syntax standards.

---

## Phase 5: User Story 3 - Apply Approved Dispositions and Restore a Clean Workspace (Priority: P3)

**Goal**: Synchronize the Stage 41 companion guide and automated test suite with kept Stage 41 examples, then run full offline verification.

**Independent Test**: Run `pytest -m "not live_llm" -v` and confirm `test_step_41_and_43_to_47_cli_outputs_match_lesson_topics` and `tests/test_markdown_gfm.py` pass with zero failures.

### Implementation for User Story 3

- [X] T009 [P] [US3] Apply `H-41-SYNC-DOC` by updating the collection tree (`hr_notice.txt`, `expense_guide.txt`, `security_rule.txt`, `cafe_coffee.txt`, `cafe_bakery.txt`, `cafe_event.txt`), chunk count (`1` -> `5`), and stage `34.` -> `35.` link label per `specs/018-review-lesson-edits/data-model.md` in `docs/41_영구_카테고리_컬렉션_기초.md`
- [X] T010 [P] [US3] Apply `H-41-SYNC-TEST` by updating Stage 41 stdout assertions (`총 청크 수:`, `5개 -> 5개`, `'policy' 컬렉션 한정 검색 결과`, `'menu' 컬렉션 한정 검색 결과`) per `specs/018-review-lesson-edits/data-model.md` in `tests/test_lab_outputs.py`
- [X] T011 [US3] Execute `uv run pytest -m "not live_llm" -v` across `tests/test_lab_outputs.py`, `tests/test_markdown_gfm.py`, and the full offline suite to confirm zero regressions (depends on T005, T006, T007, T009, T010)

**Checkpoint**: User Story 3 complete — lesson code, companion guide, and automated tests are synchronized and passing.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final end-to-end validation and strict scope isolation check.

- [X] T012 Run the remaining `specs/018-review-lesson-edits/quickstart.md` standalone checks (`py_compile -W error` and direct execution of `41_category_store_base.py`)
- [X] T013 Confirm via `git status --short` that all 20 non-lesson files (`.agents/skills/*`, `.specify/*`) remain untouched per `FR-008`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Starts immediately.
- **Foundational (Phase 2)**: Depends on Phase 1 (`T003` approval gate blocks all file edits).
- **User Story 1 (Phase 3)**: Depends on `T003`.
- **User Story 2 (Phase 4)**: Depends on `T003`; independent of `T005` (`35_web_doc_upload_rag.py`), sequential within `41_category_store_base.py` (`T006` -> `T007` -> `T008`).
- **User Story 3 (Phase 5)**: `T009` and `T010` can run in parallel after `T003`; `T011` depends on `T005`, `T007`, `T009`, `T010`.
- **Polish (Phase 6)**: Depends on `T011`.

### Parallel Opportunities

- `T005` (`35_web_doc_upload_rag.py`), `T006` (`41_category_store_base.py`), `T009` (`docs/41_영구_카테고리_컬렉션_기초.md`), and `T010` (`tests/test_lab_outputs.py`) touch different files and can run in parallel once `T003` is approved.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 (`T001`–`T002`) and Phase 2 approval (`T003`).
2. Complete Phase 3 (`T004`–`T005`) to cleanly finalize `35_web_doc_upload_rag.py`.
3. Validate Stage 35 independently, then proceed to Stage 41 (`US2`) and companion synchronization (`US3`).
