---

description: "Task list for RAG Triad retrieval & groundedness automated verification tests"
---

# Tasks: RAG Similarity Retrieval & Document-Grounded Answer Verification

**Input**: Design documents from `/specs/013-rag-retrieval-groundedness-tests/`  
**Prerequisites**: [plan.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/plan.md), [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/spec.md), [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/research.md), [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/data-model.md), [rag-eval-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/contracts/rag-eval-contract.md), [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/quickstart.md)

**Tests**: TDD-first unit tests in `tests/test_rag_eval.py` for `rag_helpers/rag_eval.py`, plus retrieval, cassette groundedness, and `@pytest.mark.live_llm` integration tests in `tests/test_rag_grounding.py`.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Belongs to a specific user story (`US1`, `US2`, `US3`) — omitted in Setup, Foundational, and Polish phases

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Register the `live_llm` pytest marker and confirm baseline test health.

- [X] T001 Register `live_llm` pytest marker in pyproject.toml and verify existing tests pass

---

## Phase 2: Foundational (TDD Gate — RAG Triad Evaluation Helpers)

**Purpose**: Build and verify the pure-Python `Hit Rate@k`, `Recall@k`, and RAG Triad diagnostic evaluators before writing domain retrieval/grounding tests.

**⚠️ CRITICAL**: Write failing tests (`T002`) and confirm Red (`T003`) before implementing `rag_helpers/rag_eval.py` (`T004`).

- [X] T002 Write TDD unit tests in tests/test_rag_eval.py for `hit_rate_at_k`, `recall_at_k`, `verify_groundedness`, and `verify_out_of_scope_refusal` covering `GroundingCheckResult.passed`, `GroundingCheckResult.failed_leg`, `GroundingCheckResult.diagnosis`, `GroundingCheckResult.missing_from_context`, and `GroundingCheckResult.missing_from_answer` from data-model.md
- [X] T003 Run `uv run pytest tests/test_rag_eval.py -v` in tests/test_rag_eval.py to confirm Red failure before implementing `rag_eval.py`
- [X] T004 Implement `rag_helpers/rag_eval.py` (`hit_rate_at_k`, `recall_at_k`, `GroundingCheckResult`, `verify_groundedness`, `verify_out_of_scope_refusal` with Korean Triad diagnostics and upgrade hints) and verify `tests/test_rag_eval.py` passes (depends on T003)

**Checkpoint**: Foundation ready — `rag_eval` metrics and Triad diagnostics pass TDD verification.

---

## Phase 3: User Story 1 - Verify Similarity-Based Top-k Chunk Retrieval (Priority: P1) 🎯 MVP

**Goal**: Prove with real `BAAI/bge-m3` embeddings and real curriculum corpora that semantic similarity ranks relevant sentences higher and meets `Hit Rate@k == 1.0`, `Recall@k >= 0.8`, and zero cross-category leakage across 4 domains.

**Independent Test**: Run `uv run pytest tests/test_rag_grounding.py -k "similarity or retrieval or isolation" -v` offline with 0 failures.

### Implementation for User Story 1

- [X] T005 [US1] Create `tests/test_rag_grounding.py` implementing real `BAAI/bge-m3` similarity ranking (`14`) and 4-domain Top-k retrieval + category-isolation negative tests enforcing `GoldenQueryCase.domain`, `GoldenQueryCase.query`, `GoldenQueryCase.expected_doc_ids`, `GoldenQueryCase.k`, `GoldenQueryCase.min_hit_rate`, and `GoldenQueryCase.min_recall` from data-model.md (depends on T004)

**Checkpoint**: User Story 1 retrieval & similarity gates verified offline.

---

## Phase 4: User Story 2 - Verify Context Assembly & Document-Grounded Answers / Refusals (Priority: P2)

**Goal**: Prove that retrieved Top-k chunks are assembled into prompt context and that RAG answers strictly reflect context facts + source attribution while refusing out-of-scope queries.

**Independent Test**: Run `uv run pytest tests/test_rag_grounding.py -k "context or cassette" -v` offline with 0 failures.

### Implementation for User Story 2

- [X] T006 [P] [US2] Create sanitized recorded real-response fixture `tests/fixtures/rag_grounding_cassettes.json` capturing real workspace RAG responses (in-scope tabular/markdown/wine-wiki + out-of-scope refusal) with zero secrets
- [X] T007 [US2] Add context-assembly (`format_docs_for_context` + `build_rag_prompt_template`) and cassette-replay `verify_groundedness` / `verify_out_of_scope_refusal` tests in tests/test_rag_grounding.py (depends on T004, T006)

**Checkpoint**: User Stories 1 AND 2 pass offline deterministically.

---

## Phase 5: User Story 3 - Deterministic Offline Execution & Live Integration Separation (Priority: P3)

**Goal**: Separate deterministic offline retrieval/cassette tests from `@pytest.mark.live_llm` live-provider end-to-end groundedness tests.

**Independent Test**: Run both `-m "not live_llm"` and `-m live_llm` on `tests/test_rag_grounding.py`.

### Implementation for User Story 3

- [X] T008 [US3] Add `@pytest.mark.live_llm` end-to-end RAG groundedness and out-of-scope refusal tests in tests/test_rag_grounding.py using real Top-k retrieved chunks and `invoke_with_fallback` (skipping cleanly when no provider is configured)
- [X] T009 [US3] Verify offline (`-m "not live_llm"`) and live (`-m live_llm`) execution of tests/test_rag_eval.py and tests/test_rag_grounding.py

**Checkpoint**: Both offline CI layer and live end-to-end layer verified.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Full repository compile and regression verification per [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/quickstart.md).

- [X] T010 Run `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py && uv run pytest -m "not live_llm" -v` across repository root and tests/
- [X] T011 Run full `uv run pytest -v` to confirm `0` failures across all tests

---

## Dependencies & Execution Order

- **Setup (`T001`)** → **Foundational TDD (`T002` → `T003` → `T004`)** → **US1 Retrieval (`T005`)** & **US2 Cassette (`T006` → `T007`)** → **US3 Live Separation (`T008` → `T009`)** → **Polish (`T010` → `T011`)**.
