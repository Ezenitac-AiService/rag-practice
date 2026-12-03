---

description: "Task list for auditing actual runtime outputs of all 24 labs against lesson topics and remediating gaps"
---

# Tasks: Lab Actual Output vs. Lesson Topic Audit & Alignment

**Input**: Design documents from `/specs/012-lab-output-topic-audit/`  
**Prerequisites**: [plan.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/plan.md), [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/spec.md), [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/research.md), [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/data-model.md), [output-audit-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/contracts/output-audit-contract.md), [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/quickstart.md)

**Tests**: Automated output-signal regression tests in `tests/test_lab_outputs.py` are required (`FR-007`) alongside existing `tests/` and `py_compile`.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Belongs to a specific user story (`US1`, `US2`, `US3`) — omitted in Setup and Polish phases

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Verify current repository test baseline before running the 24-lab output audit.

- [X] T001 Verify baseline compile and tests pass via `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py && uv run pytest -v` across repository root and tests/

---

## Phase 2: User Story 1 - Actual Output vs. Lesson Topic Audit Across All 24 Labs (Priority: P1) 🎯 MVP

**Goal**: Execute all `24` labs (`11`–`64`), capture real observed stdout/files/Streamlit UI outputs and third-party warnings, compare against `docs/*.md` learning objectives, and record verdicts in `specs/012-lab-output-topic-audit/audit-report.md`.

**Independent Test**: `specs/012-lab-output-topic-audit/audit-report.md` contains `24/24` completed `Lab Output Audit Record` entries with verbatim evidence and explicit `Aligned` or `Gap Found` verdicts.

### Implementation for User Story 1

- [X] T002 [P] [US1] Execute CLI Category 10 & 20 labs (`11_settings_and_llm.py` through `23_modern_pdf_rag.py`) with deterministic stdin inputs, capture stdout and warnings, and record `Lab Output Audit Record.step_id`, `Lab Output Audit Record.mode`, `Lab Output Audit Record.script_path`, `Lab Output Audit Record.doc_path`, `Lab Output Audit Record.expected_signals`, `Lab Output Audit Record.observed_evidence`, `Lab Output Audit Record.warnings_observed`, `Lab Output Audit Record.verdict`, and `Lab Output Audit Record.gap_type` from data-model.md into specs/012-lab-output-topic-audit/audit-report.md
- [X] T003 [P] [US1] Execute CLI Category 40, 50 & 60 labs (`41_category_store_base.py`, `43_multiformat_parser_base.py`, `51_wine_wiki_base.py`, `53_vision_base.py`, `61_local_korean_tts_base.py`, `62_local_korean_tts.py`) with deterministic stdin inputs, capture stdout/generated `.wav`/warnings, and record their `Lab Output Audit Record` entries in specs/012-lab-output-topic-audit/audit-report.md
- [X] T004 [US1] Execute all `10` Streamlit web labs (`31_streamlit_ui_base.py`, `32_streamlit_chatbot.py`, `33_streamlit_rag_chatbot.py`, `34_web_doc_upload_rag.py`, `42_category_rag_chatbot.py`, `44_multiformat_rag_chatbot.py`, `52_wine_wiki_rag.py`, `54_wine_sommelier_vision_rag.py`, `63_voice_chatbot.py`, `64_voice_rag_chatbot.py`) via `streamlit.testing.v1.AppTest`, inspect rendered messages/citations/refusals/`st.audio`/warnings, and complete all `24` `Lab Output Audit Record` entries in specs/012-lab-output-topic-audit/audit-report.md (depends on T002, T003)

**Checkpoint**: Full 24-step output audit evidence and `Gap Found` inventory recorded in `audit-report.md`.

---

## Phase 3: User Story 2 - Remediate Output Gaps Where Lesson Topics Are Not Visible (Priority: P2)

**Goal**: Fix all confirmed Output Gaps (missing topic signals, missing citations, confusing third-party warnings) in `[1-6][0-9]_*.py` and synchronize `docs/[1-6][0-9]_*.md` with aligned expectations and learner guidance.

**Independent Test**: Re-run every remediated lab and verify `0` unresolved gaps remain in `specs/012-lab-output-topic-audit/audit-report.md`.

### Implementation for User Story 2

- [X] T005 [US2] Remediate all confirmed Output Gaps in affected `[1-6][0-9]_*.py` lab scripts (adding missing pedagogical output signals, beginner Korean labels/comments, and removing confusing third-party `DeprecationWarning` / `RapidOCR` warnings) per specs/012-lab-output-topic-audit/audit-report.md
- [X] T006 [P] [US2] Update affected `docs/[1-6][0-9]_*.md` guides to resolve Doc Alignment Gaps and add clear learner notes about warning-free / output verification behavior while preserving introduction Mermaid diagrams and GFM rules
- [X] T007 [US2] Re-execute all remediated labs and update specs/012-lab-output-topic-audit/audit-report.md to mark every `Gap Found` item as `Resolved` with fresh observed output evidence (`0` unresolved gaps remaining) (depends on T005, T006)

**Checkpoint**: All 24 labs visibly demonstrate their lesson topics with `0` unresolved gaps.

---

## Phase 4: User Story 3 - Repeatable Output-Topic Verification & Regression Safety (Priority: P3)

**Goal**: Lock in key pedagogical output signals, warning hygiene, and Streamlit `AppTest` UI checks in `tests/test_lab_outputs.py`.

**Independent Test**: Run `uv run pytest tests/test_lab_outputs.py -v` and confirm `100%` pass.

### Implementation for User Story 3

- [X] T008 [P] [US3] Create `tests/test_lab_outputs.py` verifying deterministic CLI output signals, zero third-party warnings, and Streamlit `AppTest` UI rendering/controls across all `10` web apps (`31`, `32`, `33`, `34`, `42`, `44`, `52`, `54`, `63`, `64`) per specs/012-lab-output-topic-audit/contracts/output-audit-contract.md
- [X] T009 [US3] Execute `uv run pytest tests/test_lab_outputs.py -v` in tests/test_lab_outputs.py and fix any assertion or script discrepancy until `100%` pass (depends on T008)

**Checkpoint**: Repeatable automated output-signal tests pass alongside GFM and helper tests.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final full-suite verification and live browser spot-check per [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/quickstart.md).

- [X] T010 Run full regression check `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py && uv run pytest -v` across repository root and tests/
- [X] T011 Perform live browser spot-check on `64_voice_rag_chatbot.py` (dual-mode RAG/Sommelier, `**참고 출처:**`, `st.audio`) per specs/012-lab-output-topic-audit/quickstart.md

---

## Dependencies & Execution Order

- **Setup (`T001`)** → **US1 Audit (`T002`, `T003` in parallel → `T004`)** → **US2 Remediation (`T005`, `T006` → `T007`)** → **US3 Automated Output Tests (`T008` → `T009`)** → **Polish (`T010` → `T011`)**.

---

## Phase 6: Convergence

**Purpose**: Close real interactive verification gaps in Streamlit web labs (`34`, `42`, `44`, `52`, `54`, `64`) where only empty/initial states were previously checked.

- [X] T012 Drive `34_web_doc_upload_rag.py`, `42_category_rag_chatbot.py`, and `44_multiformat_rag_chatbot.py` with real uploaded sample files (`data/samples/sample.txt`, `sample.md`, etc.), submit domain queries, and verify grounded answers plus `**참고 출처:**` output (and remediate any gap found) per US1/AC2 (partial)
- [X] T013 Index `data/wine_wiki_articles.json` into `./chroma_db_wine` via `52_wine_wiki_rag.py` UI/helper, submit a Korean wine query, and verify cross-lingual recommendation plus `**참고 Wine Wiki:**` / Wikipedia URL output per FR-001 and docs/52_WineWiki_교차언어_웹RAG.md (partial)
- [X] T014 Drive `54_wine_sommelier_vision_rag.py` and `64_voice_rag_chatbot.py` end-to-end with real food photo upload (`data/samples/sample_food.jpg`), mode switching (`문서 카테고리 RAG` ↔ `와인 소믈리에`), and verify Vision analysis, wine pairing, `**참고 출처:**`, and `st.audio` WAV output (and remediate any gap found) per US1/AC2 (partial)
- [X] T015 Update `specs/012-lab-output-topic-audit/audit-report.md` with verbatim interactive evidence from `T012`–`T014` (plus any code/doc fixes) and re-run `uv run pytest -v` to confirm 100% pass per SC-001 and SC-004 (partial)
