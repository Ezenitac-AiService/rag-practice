---

description: "Task list for Feature 014: Curriculum Self-Evaluation Integration, Numeric Formatting Clarity & Cassette Maintenance"
---

# Tasks: Curriculum Self-Evaluation Integration, Numeric Formatting Clarity & Cassette Maintenance

**Input**: Design documents from `/specs/014-rag-eval-curriculum-polish/`  
**Prerequisites**: [plan.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/014-rag-eval-curriculum-polish/plan.md), [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/014-rag-eval-curriculum-polish/spec.md), [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/014-rag-eval-curriculum-polish/research.md), [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/014-rag-eval-curriculum-polish/data-model.md), [contracts/self-eval-ui-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/014-rag-eval-curriculum-polish/contracts/self-eval-ui-contract.md)

**Organization**: Tasks are grouped by user story (`US1` → `US2` → `US3`) so each increment is independently implementable and testable.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`US1`, `US2`, `US3`)

---

## Phase 1: Setup & Baseline Inspection

**Purpose**: Inspect target files before editing so existing comments, layout, and tests remain intact.

- [X] T001 Inspect `33_streamlit_rag_chatbot.py`, `21_tabular_rag.py`, `docs/21_엑셀표_RAG.md`, and `tests/test_lab_outputs.py` to locate exact insertion points

---

## Phase 2: User Story 1 - Learner-Facing RAG Self-Evaluation & Upgrade Guidance (Priority: P1) 🎯 MVP

**Goal**: Provide a collapsible RAG Triad self-evaluation panel inside `33_streamlit_rag_chatbot.py` powered by `rag_helpers/rag_eval.py`, supporting deterministic offline preset evaluation and optional latest-turn evaluation.

**Independent Test**: Run `uv run pytest tests/test_lab_outputs.py -k "33" -v` and verify Step 33 renders the collapsible self-evaluation panel and produces Korean Triad pass/fail diagnostics offline.

### Tests & Implementation for User Story 1

- [X] T002 [US1] Add Streamlit `AppTest` verification in `tests/test_lab_outputs.py` asserting that `33_streamlit_rag_chatbot.py` renders the self-evaluation expander and evaluates both passing and failing presets from [contracts/self-eval-ui-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/014-rag-eval-curriculum-polish/contracts/self-eval-ui-contract.md)
- [X] T003 [US1] Implement the collapsible RAG Triad self-evaluation expander in `33_streamlit_rag_chatbot.py` using `rag_helpers.rag_eval` (`verify_groundedness`, `verify_out_of_scope_refusal`) and enforcing `SelfEvaluationPreset.label`, `SelfEvaluationPreset.mode`, `SelfEvaluationPreset.context`, `SelfEvaluationPreset.answer`, `SelfEvaluationPreset.required_facts`, and `SelfEvaluationPreset.upgrade_hint` from [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/014-rag-eval-curriculum-polish/data-model.md) (depends on T001, T002)
- [X] T004 [US1] Run `uv run pytest tests/test_lab_outputs.py -v` to verify Step 33 `AppTest` passes with zero regressions (depends on T003)

**Checkpoint**: User Story 1 (MVP) self-evaluation UI is functional and verified offline.

---

## Phase 3: User Story 2 - Clear Pedagogical Guidance on Tabular Numeric Formatting (Priority: P2)

**Goal**: Clarify in plain Korean that raw numbers in `car_prices.xlsx` (e.g., `4086000`) and comma-formatted LLM answers (e.g., `4,086,000`) represent the same grounded fact.

**Independent Test**: Inspect `21_tabular_rag.py` and `docs/21_엑셀표_RAG.md`, and run `uv run pytest tests/test_markdown_gfm.py -v` + `uv run python -W error -m py_compile 21_tabular_rag.py`.

### Implementation for User Story 2

- [X] T005 [P] [US2] Add beginner-friendly Korean comments in `21_tabular_rag.py` explaining raw table numeric values (`4086000`) vs comma-formatted LLM outputs (`4,086,000`)
- [X] T006 [P] [US2] Add a plain-Korean numeric formatting note in `docs/21_엑셀표_RAG.md` following GFM/CommonMark rules

**Checkpoint**: User Story 2 tabular numeric formatting clarity is complete and GFM-safe.

---

## Phase 4: User Story 3 - Maintainable Cassette Refresh Workflow for Instructors (Priority: P3)

**Goal**: Document a step-by-step live verification, secret-scrubbing, and manual cassette refresh procedure in `docs/RAG_품질검증_및_카세트_운영가이드.md`.

**Independent Test**: Run `uv run pytest tests/test_markdown_gfm.py -v` and confirm the guide passes all GFM checks and covers live verification, secret scrubbing, and offline cassette validation.

### Implementation for User Story 3

- [X] T007 [P] [US3] Create `docs/RAG_품질검증_및_카세트_운영가이드.md` documenting `@pytest.mark.live_llm` verification, secret-scrubbing checklist, and manual refresh steps for `tests/fixtures/rag_grounding_cassettes.json`

**Checkpoint**: User Story 3 cassette maintenance documentation is complete.

---

## Phase 5: Polish & Cross-Cutting Verification

**Purpose**: Full repository compile, GFM validation, and offline regression check per [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/014-rag-eval-curriculum-polish/quickstart.md).

- [X] T008 Run `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py && uv run pytest tests/test_lab_outputs.py tests/test_markdown_gfm.py tests/test_rag_eval.py -v`
- [X] T009 Run `uv run pytest -m "not live_llm" -v` across the full repository test suite to confirm `0` failures

---

## Dependencies & Execution Order

- **Phase 1 (`T001`)** → **US1 (`T002` → `T003` → `T004`)**
- **US2 (`T005`, `T006`)** and **US3 (`T007`)** have no dependency on `US1` and can run in parallel (`[P]`) on separate files.
- **Polish (`T008` → `T009`)** runs after `US1`, `US2`, and `US3` complete.

### Parallel Example

```bash
# US2 and US3 documentation/comment tasks can be executed in parallel:
T005: 21_tabular_rag.py
T006: docs/21_엑셀표_RAG.md
T007: docs/RAG_품질검증_및_카세트_운영가이드.md
```

### Suggested MVP Scope

- **User Story 1 (`T001`–`T004`)**: Delivers the interactive collapsible RAG Triad self-evaluation panel in `33_streamlit_rag_chatbot.py` with offline verification.

---

## Phase 6: Convergence

- [X] T010 Clear `st.session_state.latest_rag_turn = None` when clicking `"대화 기록 초기화"` and guard empty `self_eval_facts_input` in `"최근 채팅 답변 직접 점검"` mode in `33_streamlit_rag_chatbot.py` per `FR-002` and `contracts/self-eval-ui-contract.md` (partial)
- [X] T011 Extend `test_step_33_self_evaluation_expander_offline_presets` in `tests/test_lab_outputs.py` to verify the 3rd offline preset (`"범위 밖 질문 거절 예시"`), the `"최근 채팅 답변 직접 점검"` session-state flow, and reset clearing of `latest_rag_turn` per `contracts/self-eval-ui-contract.md` and `SC-001` (partial)
- [X] T012 Run `uv run pytest tests/test_lab_outputs.py -v` and `uv run python -W error -m py_compile 33_streamlit_rag_chatbot.py` to confirm convergence fixes pass with `0` regressions per `FR-005` (partial)
