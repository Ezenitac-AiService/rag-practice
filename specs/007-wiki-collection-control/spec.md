# Feature Specification: Explicit Count, Incremental Skip & Revision-Check Control for Wine Wiki

**Feature Branch**: `007-wiki-collection-control`  
**Created**: 2026-12-02  
**Status**: Clarified  
**Input**: User description: "Explicitly control Wine Wiki collection quantity in Stages 51 and 52, clarify skip-existing vs full refresh vs revision-based incremental update, and refresh the vector index."

## Clarifications

### Session 2026-12-02

- Q: In `51_wine_wiki_base.py`, what should happen when pressing Enter at the count prompt, and how wide should the topic range be? → A: Default to `0` (reuse existing local snapshot safely offline), and widen the topic pool to 12 wine topics (`1`–`12`) so trainees can enter any count from `1` to `12` to fetch live.
- Q: In `52_wine_wiki_rag.py`, what collection modes and default should be offered? → A: Support three explicit modes—`신규만 수집 (기존 건너뛰기)` (default), `변경된 문서만 재수집 (revid·timestamp 비교)`, and `전체 재수집`—alongside an explicit target count (`1`–`12`).
- Q: Why did `52` refuse Korean/specific dishes (`파전`, `봉골레 스파게티`) even when Wine Wiki docs were retrieved, and where should the fix apply? → A: `52`, `54`, and `64` (sommelier mode) reused the strict literal-fact `build_rag_prompt_template`, which refuses whenever exact dish names are absent in English Wikipedia. Add a dedicated wine-pairing prompt template (`build_wine_pairing_prompt_template`) and apply it across `52`, `54`, and `64` (sommelier mode) so retrieved pairing principles (acidity, bubbles, body, seafood/fried dish matching) drive recommendations while missing attributes (e.g., retail price) are explicitly noted as absent from the wiki.

## Background & Current Gaps

1. **Stage 51 (`51_wine_wiki_base.py`)**: Always reuses `data/wine_wiki_articles.json` when present and never lets trainees specify a count (`1`–`12`) to observe live collection.
2. **Stage 52 (`52_wine_wiki_rag.py`) & `rag_helpers/wine_wiki.py`**: Currently exposes only a single blind `"Wikipedia API에서 최신 문서 다시 수집"` button with no count limit, no skip-existing/revision-check control, and no explicit retriever/index refresh feedback.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Explicit Count (0 or 1–12) in Stage 51 Base (Priority: P1)

As a trainee running `51_wine_wiki_base.py`, I want to enter `0` (or press Enter) to reuse the local snapshot, or enter `1`–`12` to explicitly fetch that many wine topics from Wikipedia, so I can directly observe count-controlled API collection.

**Why this priority**: Answers the immediate classroom question of how to control collection volume in the standalone base lesson.

**Independent Test**: Entering `0`/Enter reuses `data/wine_wiki_articles.json`; entering `1`–`12` fetches that exact number of topics per-title with compliant `User-Agent` and indexes them in memory.

**Acceptance Scenarios**:

1. **Given** `51_wine_wiki_base.py` running in the terminal, **When** the trainee enters `N` (`1`–`12`), **Then** the script fetches `N` topics from the 12-topic pool and prints the collected titles.
2. **Given** the trainee presses Enter (`0`), **When** `data/wine_wiki_articles.json` exists, **Then** the script reuses the local snapshot without network requests.

---

### User Story 2 - Count Selector & 3-Mode Collection in Stage 52 Web App (Priority: P1)

As a trainee using `52_wine_wiki_rag.py`, I want the sidebar to show how many Wine Wiki articles are currently saved, let me pick a target count (`1`–`12`), and let me choose among three collection modes (`기존 건너뛰기` default, `변경된 문서만 재수집`, `전체 재수집`) before collecting and refreshing the vector index.

**Why this priority**: Makes collection volume, incremental skip, revision-based change detection, and index updates completely transparent.

**Independent Test**: Unit tests verify `limit`, `skip_existing`, and revision/timestamp change detection (`revid` / `timestamp > fetched_at`), while `52` renders the controls and clears/updates the retriever when new data is saved.

**Acceptance Scenarios**:

1. **Given** an existing snapshot and `기존 건너뛰기` mode (default), **When** the user selects count `N` and clicks collect, **Then** already-saved titles are skipped with `0` unnecessary extract requests for them, only missing titles up to `N` are fetched, and fetched vs. skipped counts are displayed.
2. **Given** `변경된 문서만 재수집` mode, **When** the user clicks collect, **Then** a lightweight batch metadata check (`revid` & `timestamp`) detects which existing articles were edited on Wikipedia (`remote_revid != local_revid` or `remote_timestamp > local_fetched_at`) and re-fetches only updated or missing articles.
3. **Given** `전체 재수집` mode with count `N`, **When** the user clicks collect, **Then** all `N` topics are freshly fetched, saved to the snapshot, and the vector store/retriever cache is refreshed.

---

### Edge Cases

- What happens if a trainee enters an invalid count in `51` (negative, non-numeric, `> 12`)? The script validates/clamps with clear Korean guidance.
- What happens if `skip_existing` or `changed_only` finds `0` new/updated articles? No extract requests are made, and a clear Korean summary (`새로 수집 0건 / 건너뜀 N건`) is shown.
- What happens if an older local snapshot lacks `revid`? Revision comparison falls back cleanly to comparing `remote_timestamp > local_fetched_at`.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `rag_helpers/wine_wiki.py` MUST support explicit target count (`limit: int | None`), collection mode (`"skip_existing"` | `"changed_only"` | `"overwrite"`), and lightweight batch revision metadata checking (`prop=revisions&rvprop=ids|timestamp`) while preserving backward-compatible defaults for `54` and `64`.
- **FR-002**: `51_wine_wiki_base.py` MUST expand its topic pool to 12 wine topics (`1`–`12`), default to `0` (reuse existing snapshot) on Enter, and fetch `N` topics per-title when `1`–`12` is entered.
- **FR-003**: `52_wine_wiki_rag.py` sidebar MUST display the current saved article count, a target count control (`1`–`12`), a 3-mode collection selector (defaulting to `기존 건너뛰기`), fetched/skipped/updated counts, and refresh the vector index/retriever cache when articles change.
- **FR-004**: Unit tests in `tests/test_wine_wiki.py` MUST verify `limit`, `skip_existing`, and `changed_only` (`revid` and `timestamp > fetched_at` fallback) using deterministic local fixtures.
- **FR-005**: Edited lesson scripts (`51`, `52`, `54`, `64`) MUST continue to obey the <= 70 display-column rule, `py_compile -W error`, and `uv run pytest -v`.
- **FR-006**: `rag_helpers/rag_utils.py` MUST provide `build_wine_pairing_prompt_template()`, and `52`, `54`, and `64` (sommelier mode) MUST use it so retrieved Wine Wiki pairing principles are applied to Korean/specific dishes (like `파전` or `봉골레 스파게티`), while attributes absent from the wiki (such as exact prices) are clearly noted rather than refusing the entire recommendation; strict refusal in `build_rag_prompt_template()` for policy/tabular RAG (`21`–`44`, `64` document mode) MUST remain unchanged.

### Key Entities

- **Collection Plan (`limit`, `mode`)**: Controls target slice (`1`–`12`) and whether existing titles are skipped, checked via MediaWiki `revid`/`timestamp`, or overwritten.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Trainees can explicitly specify collection counts (`0` or `1`–`12` in `51`; `1`–`12` in `52`) and choose among all 3 incremental/refresh modes in `52`.
- **SC-002**: `skip_existing` and `changed_only` avoid redundant full-extract HTTP requests for unchanged articles.
- **SC-003**: `uv run pytest -v` (with new unit tests), `py_compile -W error`, and 70-column checks across all 50 files all pass.

## Assumptions

- `DEFAULT_WINE_TOPICS` (12 topics) is shared consistently between `51` and `52`.
- Existing callers (`54`, `64`) continue to work unchanged.
