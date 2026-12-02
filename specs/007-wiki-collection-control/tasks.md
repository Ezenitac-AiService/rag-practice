---

description: "Task list for explicit Wine Wiki count, incremental skip/revision check, and pairing prompt"
---

# Tasks: Wine Wiki Collection Control & Sommelier Pairing Prompt

**Input**: Design documents from `/specs/007-wiki-collection-control/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: User story label (`US1`, `US2`)

---

## Phase 1: Helpers & Unit Tests (Test-First)

**Purpose**: Implement `wine_wiki.py` incremental/revision collection and `rag_utils.py` wine pairing prompt with deterministic unit tests.

- [x] T001 [P] [US2] Add unit tests in `tests/test_wine_wiki.py` for `build_wikipedia_revision_params`, `limit`, `skip_existing`, and `changed_only` (`revid` and `timestamp > fetched_at` fallback)
- [x] T002 [P] [US2] Add unit test in `tests/test_rag_utils.py` verifying `build_wine_pairing_prompt_template()` instructs pairing-principle reasoning and missing-attribute disclosure while `build_rag_prompt_template()` stays unchanged
- [x] T003 [US2] Implement `build_wikipedia_revision_params`, `fetch_wikipedia_revisions`, `CollectionSummary`, and `collect_wine_wiki_articles` (plus `limit` on `fetch_wikipedia_articles`) in `rag_helpers/wine_wiki.py` (depends on T001)
- [x] T004 [P] [US2] Implement `build_wine_pairing_prompt_template()` in `rag_helpers/rag_utils.py` (depends on T002)

---

## Phase 2: User Story 1 - Stage 51 Explicit Count & Snapshot Reuse (Priority: P1)

**Goal**: Let trainees choose `0` (Enter = reuse snapshot) or `1`–`12` topics to fetch live in `51_wine_wiki_base.py`.

- [x] T005 [US1] Update `51_wine_wiki_base.py` to use 12 wine topics, prompt `0` (or Enter = reuse `data/wine_wiki_articles.json`) vs `1`–`12` live per-topic fetch with `User-Agent` (saving to `data/wine_wiki_base_sample.json` without truncating the shared 12-article snapshot), validate invalid input, and stay <= 70 display columns

---

## Phase 3: User Story 2 - Stage 52 Controls & 52/54/64 Pairing Prompt (Priority: P1)

**Goal**: Add explicit count (`1`–`12`), 3-mode selector (`기존 건너뛰기` / `변경된 문서만 재수집` / `전체 재수집`), Windows-safe index/cache refresh to `52`, and wire `build_wine_pairing_prompt_template()` into `52`, `54`, and `64` (sommelier mode).

- [x] T006 [US2] Update `52_wine_wiki_rag.py` sidebar with saved count, `1`–`12` slider, 3-mode radio, `collect_wine_wiki_articles` call, Windows-safe Chroma collection replacement (`delete(ids)` + `add_documents(docs)` + `load_wine_retriever.clear()`), and `build_wine_pairing_prompt_template()` (<= 70 display columns)
- [x] T007 [P] [US2] Wire `build_wine_pairing_prompt_template()` into `54_wine_sommelier_vision_rag.py` and `64_voice_rag_chatbot.py` (sommelier mode only; keep document RAG mode strict) while keeping <= 70 display columns

---

## Phase 4: Verification

**Purpose**: Verify unit tests, `51` smoke test, 70-col compliance, `py_compile -W error`, and full `pytest`.

- [x] T008 Run `quickstart.md` verification (`tests/test_wine_wiki.py`, `tests/test_rag_utils.py`, `51` Enter smoke test, 70-col check on `51`/`52`/`54`/`64`, `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/wine_wiki.py rag_helpers/rag_utils.py`, and `uv run pytest -v`)
