---

description: "Task list for adding beginner-friendly introduction Mermaid diagrams to all 25 docs/*.md lessons"
---

# Tasks: Lesson Introduction Mermaid Diagrams

**Input**: Design documents from `/specs/009-docs-intro-mermaid/`  
**Prerequisites**: [plan.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/plan.md), [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/spec.md), [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/research.md), [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/data-model.md), [mermaid-diagram-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/contracts/mermaid-diagram-contract.md), [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/quickstart.md)

**Tests**: Automated TDD validation tests are required per Constitution Principle IV and `spec.md` (`FR-008`, `SC-001`–`SC-003`). Write failing tests in `tests/test_markdown_gfm.py` before editing `docs/*.md`.

**Organization**: Tasks are grouped by setup, foundational TDD gate, user stories (`US1`, `US2`, `US3`), and polish.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Belongs to a specific user story (`US1`, `US2`, `US3`) — omitted in Setup, Foundational, and Polish phases

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Verify baseline test health before introducing new Mermaid lint rules.

- [X] T001 Verify baseline repository tests pass via `uv run pytest tests/test_markdown_gfm.py -v` in tests/test_markdown_gfm.py

---

## Phase 2: Foundational (TDD Gate — Mermaid Contract Tests)

**Purpose**: Extend the automated Markdown regression suite to enforce [mermaid-diagram-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/contracts/mermaid-diagram-contract.md) and [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/data-model.md) before editing any lesson file.

**⚠️ CRITICAL**: No `docs/*.md` edits may begin until the new test fails (Red) on the unmodified lesson files.

- [X] T002 Add introduction Mermaid validation tests in tests/test_markdown_gfm.py targeting only the 25 `docs/*.md` files (excluding `README.md`) to enforce `Lesson Document.filename`, `Lesson Document.h1_title`, `Lesson Document.metadata_lines`, `Lesson Document.intro_mermaid`, `Lesson Document.first_h2_heading`, `Introduction Mermaid Diagram.fence_open`, `Introduction Mermaid Diagram.diagram_header`, `Introduction Mermaid Diagram.quoting_rule`, `Introduction Mermaid Diagram.html_free`, and `Introduction Mermaid Diagram.fence_close` from data-model.md (leaving `Introduction Mermaid Diagram.node_count` `4–10` as an authoring/audit guideline in `T004`–`T011`)
- [X] T003 Run `uv run pytest tests/test_markdown_gfm.py -v` against tests/test_markdown_gfm.py to confirm Red failure on unmodified `docs/*.md` files

**Checkpoint**: Foundation ready — Mermaid contract tests fail as expected on unmodified docs; lesson authoring can now begin in parallel by category.

---

## Phase 3: User Story 1 - First-Glance Visual Overview in Every Lesson Introduction (Priority: P1) 🎯 MVP

**Goal**: Embed a concise (`4–10` nodes), beginner-friendly Korean Mermaid diagram at the top introduction of all 25 `docs/*.md` files immediately after the H1 title/metadata and before the first `##` heading, while preserving all `Lesson Document.concept_ascii_block` sections untouched.

**Independent Test**: Open any `docs/*.md` file and verify a single ` ```mermaid ` block appears before the first `##` heading (`## 학습 목표` in `00`, `## 앞 단계에서 이어받는 것` in `11`–`64`) with clear Korean labels (`Introduction Mermaid Diagram.label_language`, `Introduction Mermaid Diagram.node_count` in data-model.md).

### Implementation for User Story 1

- [X] T004 [P] [US1] Add introduction Mermaid diagram (`flowchart TD`, `4–10` nodes) to docs/00_설치와_환경점검.md per `Lesson Document.intro_mermaid` and `Introduction Mermaid Diagram.label_language` in data-model.md
- [X] T005 [P] [US1] Add Category 10 introduction Mermaid diagrams (`flowchart LR`, `4–10` nodes) to docs/11_환경설정과_LLM단독호출.md, docs/12_문서로딩과_청킹.md, docs/13_임베딩_벡터변환.md, docs/14_코사인유사도_계산.md, and docs/15_FAISS_벡터DB.md per `Lesson Document.intro_mermaid` and `Lesson Document.concept_ascii_block` in data-model.md
- [X] T006 [P] [US1] Add Category 20 introduction Mermaid diagrams (`flowchart LR`, `4–10` nodes) to docs/21_엑셀표_RAG.md, docs/22_기본_PDF_RAG.md, and docs/23_현대적_마크다운_PDF_RAG.md per `Lesson Document.intro_mermaid` and `Introduction Mermaid Diagram.node_count` in data-model.md
- [X] T007 [P] [US1] Add Category 30 introduction Mermaid diagrams (`sequenceDiagram` for `31`–`32`, `flowchart LR` for `33`–`34`) to docs/31_Streamlit_웹UI_기초.md, docs/32_Streamlit_기본_웹챗봇.md, docs/33_Streamlit_PDF_RAG_챗봇.md, and docs/34_세션_문서업로드_RAG.md per `Introduction Mermaid Diagram.diagram_header` in data-model.md
- [X] T008 [P] [US1] Add Category 40 introduction Mermaid diagrams (`flowchart LR`, `4–10` nodes) to docs/41_영구_카테고리_컬렉션_기초.md, docs/42_카테고리_영구_RAG_챗봇.md, docs/43_다중포맷_문서파싱_기초.md, and docs/44_다중포맷_카테고리_RAG_챗봇.md per `Lesson Document.intro_mermaid` and `Introduction Mermaid Diagram.quoting_rule` in data-model.md
- [X] T009 [P] [US1] Add Category 50 introduction Mermaid diagrams (`flowchart LR`, `4–10` nodes) to docs/51_영문위키_교차언어_기초.md, docs/52_WineWiki_교차언어_웹RAG.md, docs/53_멀티모달_Vision_기초.md, and docs/54_음식사진_와인소믈리에_RAG.md per `Lesson Document.intro_mermaid` and `Introduction Mermaid Diagram.quoting_rule` in data-model.md
- [X] T010 [P] [US1] Add Category 60 introduction Mermaid diagrams (`flowchart LR` for `61`–`62`, `sequenceDiagram` for `63`, `flowchart TD` for `64`) to docs/61_로컬_한국어_TTS_기초.md, docs/62_로컬_한국어_TTS_모듈화.md, docs/63_음성지원_기본_웹챗봇.md, and docs/64_음성지원_통합_RAG_챗봇.md per `Introduction Mermaid Diagram.diagram_header` and `Introduction Mermaid Diagram.node_count` in data-model.md

**Checkpoint**: All 25 lesson files contain an introduction Mermaid diagram (MVP complete).

---

## Phase 4: User Story 2 - Step-Specific Pedagogical Clarity & Curriculum Continuity (Priority: P2)

**Goal**: Verify that each of the 25 diagrams accurately reflects its corresponding lesson script (`11_*.py`–`64_*.py`) and `## 앞 단계에서 이어받는 것` / `## 학습 목표`, following `Introduction Mermaid Diagram.prior_step_rule` in [data-model.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/data-model.md).

**Independent Test**: Cross-check each diagram in `docs/*.md` against its matching lab script and `## 학습 목표` section, confirming 0 fabricated components and accurate prior-step artifact links.

### Implementation for User Story 2

- [X] T011 [US2] Audit all 25 diagrams in docs/00_설치와_환경점검.md through docs/64_음성지원_통합_RAG_챗봇.md against their corresponding Python lab scripts (`[1-6][0-9]_*.py`) and `Introduction Mermaid Diagram.prior_step_rule` in data-model.md, refining any inaccurate labels or missing prior-step artifact connections

**Checkpoint**: User Stories 1 AND 2 both satisfy pedagogical accuracy and step continuity.

---

## Phase 5: User Story 3 - Clean GitHub GFM Rendering & Regression Safety (Priority: P3)

**Goal**: Guarantee 100% pass of all Mermaid syntax safety rules and existing GFM Korean Markdown rules across `README.md` and all 25 `docs/*.md` files.

**Independent Test**: Run `uv run pytest tests/test_markdown_gfm.py -v` and confirm 0 syntax, quoting, HTML, placement, or GFM delimiter failures.

### Implementation for User Story 3

- [X] T012 [US3] Execute `uv run pytest tests/test_markdown_gfm.py -v` and fix any remaining quoting, delimiter, HTML, or GFM regressions reported in docs/*.md or tests/test_markdown_gfm.py

**Checkpoint**: All 3 user stories pass automated contract and GFM checks cleanly.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final full-suite verification and visual spot-check per [quickstart.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/quickstart.md).

- [X] T013 Run full regression check `uv run python -W error -m py_compile [1-6][0-9]_*.py && uv run pytest -v` across repository root and tests/
- [X] T014 Perform visual Mermaid preview spot-check on docs/00_설치와_환경점검.md, docs/11_환경설정과_LLM단독호출.md, docs/32_Streamlit_기본_웹챗봇.md, and docs/64_음성지원_통합_RAG_챗봇.md per specs/009-docs-intro-mermaid/quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — run first (`T001`)
- **Foundational (Phase 2)**: Depends on `T001` — blocks all `docs/*.md` edits (`T002` → `T003`)
- **User Story 1 (Phase 3)**: Depends on `T003` Red confirmation; `T004`–`T010` can run in parallel across separate category file groups
- **User Story 2 (Phase 4)**: Depends on `T004`–`T010` completion (`T011`)
- **User Story 3 (Phase 5)**: Depends on `T011` (`T012`)
- **Polish (Phase 6)**: Depends on `T012` (`T013`, `T014`)

### Parallel Example: User Story 1

```bash
# After T003 confirms Red test failure, all 7 category authoring tasks can execute in parallel:
Task: "T004 [P] [US1] Add introduction Mermaid diagram to docs/00_설치와_환경점검.md"
Task: "T005 [P] [US1] Add Category 10 diagrams to docs/11..15_*.md"
Task: "T006 [P] [US1] Add Category 20 diagrams to docs/21..23_*.md"
Task: "T007 [P] [US1] Add Category 30 diagrams to docs/31..34_*.md"
Task: "T008 [P] [US1] Add Category 40 diagrams to docs/41..44_*.md"
Task: "T009 [P] [US1] Add Category 50 diagrams to docs/51..54_*.md"
Task: "T010 [P] [US1] Add Category 60 diagrams to docs/61..64_*.md"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 (`T001`) and Phase 2 TDD Gate (`T002`–`T003`).
2. Complete Phase 3 (`T004`–`T010`) so all 25 lessons have an introduction Mermaid diagram.
3. Validate against `tests/test_markdown_gfm.py`.

### Incremental Delivery

1. Setup + Foundational TDD test gate → Automated enforcement active.
2. User Story 1 (`T004`–`T010`) → All 25 lessons gain first-glance diagrams.
3. User Story 2 (`T011`) → Script-level accuracy & prior-step continuity verified.
4. User Story 3 (`T012`) + Polish (`T013`–`T014`) → Full GFM & pytest regression green.
