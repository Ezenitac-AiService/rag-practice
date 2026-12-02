# Feature Specification: Stepwise Two-Digit Curriculum Realignment (Base -> Applied -> Modular)

**Feature Branch**: `003-stepwise-base-labs`  
**Created**: 2026-12-02  
**Status**: Clarified  
**Input**: User description: "Review whether all curriculum stages strictly follow the progressive learning loop (Pure Standalone Base Practice -> Applied Integration -> Modularized Helper), identify any stages that skip the standalone base step like Stage 16 originally did, and specify the stepwise base-to-modular refactoring with two-digit [Category][Step] numbering."

## Clarifications

### Session 2026-12-02

- Q: Should the `a`/`b` split cover only Stages `12`–`15` or also include a minimal web UI base before Stage `09` and renumber the whole curriculum? → A: Include a minimal web UI base (`31`) and reorganize the entire curriculum into a clean 2-digit `[Category][Step]` numbering scheme (`11`–`64`), eliminating `a`/`b` suffixes.
- Q: Which category grouping and file-renaming strategy should be used? → A: Six thematic categories (`10`s–`60`s) with all existing `01`–`18` lesson scripts renamed cleanly to `11`–`64`:
  - **10s (Core RAG Fundamentals)**: `11` LLM baseline, `12` Chunking, `13` Embedding, `14` Similarity, `15` Vector DB
  - **20s (Domain RAG & Modern PDF)**: `21` Tabular RAG, `22` Basic PDF RAG, `23` Modern PDF RAG
  - **30s (Web Chatbot Basics -> RAG)**: `31` Minimal Web Chat UI Base (no LLM/RAG helpers), `32` Basic 2-Way Web Chatbot, `33` Pre-Indexed Web RAG Chatbot, `34` Session-Upload Web RAG Chatbot
  - **40s (Persistent Category & Multi-Format RAG)**: `41` Persistent Category Collection Base, `42` Category Web RAG Chatbot, `43` Multi-Format Parsing Base, `44` Multi-Format Category Web RAG Chatbot
  - **50s (Cross-Lingual Wiki & Multimodal Vision)**: `51` Cross-Lingual Encyclopedia Base, `52` Wine Wiki Web RAG Chatbot, `53` Multimodal Vision Base, `54` Food-Photo Vision + Wine Wiki Sommelier Web RAG
  - **60s (Local Korean TTS & Voice AI)**: `61` Local Korean TTS Base, `62` Modular Korean TTS, `63` Voice-Enabled Basic Web Chatbot, `64` Integrated Voice RAG Web Chatbot
- Q: How should sample files be provided for the new multi-format parsing (`43`) and vision (`53`) base scripts? → A: Bundle lightweight sample files in `data/samples/` (reusing existing root tabular/PDF fixtures) and auto-select the default sample when the user presses Enter at `input()`.
- Q: Should standalone base scripts (`41`, `51`) isolate or share disk storage with their web app counterparts (`42`, `52`)? → A: `41` uses a separate demo storage directory so test categories do not pollute `42`'s user categories, whereas `51` shares the `data/` encyclopedia snapshot path with `52` to avoid duplicate external downloads.

## Curriculum Audit Summary

An audit of all existing stages against the three-step pedagogical progression (**Standalone Base Practice → Applied Integration → Modularization**) identified five places where trainees jumped directly into helper-backed or multi-concept web apps without a standalone base exercise:

1. **Web Chat UI (`31` before `32`)**: Trainees jumped straight into a 2-way LLM web chatbot (`09` → `32`) without first practicing basic interactive web chat state and message history standalone (`31`).
2. **Persistent Category Store (`41` before `42`)**: Trainees used a shared category store class (`12` → `42`) without first practicing persistent collection creation, isolation, and filename replacement in a single file (`41`).
3. **Multi-Format Document Parsing (`43` before `44`)**: Trainees used a shared multi-format parser module (`13` → `44`) without first inspecting how each document format extracts text and metadata standalone (`43`).
4. **Cross-Lingual Encyclopedia Retrieval (`51` before `52`)**: Trainees used a shared encyclopedia module (`14` → `52`) without first fetching a small English snapshot and running a Korean semantic query in one file (`51`).
5. **Multimodal Vision (`53` before `54`)**: Trainees jumped straight into a full sommelier web RAG app (`15` → `54`) without first running a minimal single-file image + prompt vision script (`53`).

Meanwhile, **10s (`11`–`15`)**, **20s (`21`–`23`)**, and **60s (`61`–`64`)** already follow the Base → Applied → Modular progression and only require two-digit renumbering and updated `[이전 단계]` / `[이번 단계]` / `[다음 단계]` headers.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Standalone Multimodal Vision Base Before Sommelier RAG (Priority: P1)

As a beginner trainee, I want a minimal single-file exercise (`53`) where I provide an image (defaulting to a bundled food sample on Enter) and a question directly to the multimodal vision capability before combining vision with wine knowledge retrieval in the web sommelier (`54`).

**Why this priority**: Multimodal vision is a major paradigm shift from text-only lessons and currently has the steepest jump in the curriculum.

**Independent Test**: Running `53` with a bundled sample image prints a visual response (using primary cloud vision or local vision fallback) without launching a web UI or importing any shared vision helper module.

**Acceptance Scenarios**:

1. **Given** a bundled sample food image (or user-entered path), **When** the trainee runs `53`, **Then** the script prepares the image, invokes the 2-way multimodal vision capability inline in one file, and prints the visual description.
2. **Given** the primary cloud vision provider is unavailable or rate-limited, **When** `53` runs, **Then** it automatically falls back to the local multimodal vision model so the trainee observes the fallback mechanism directly.

---

### User Story 2 - Standalone Cross-Lingual Encyclopedia Retrieval Base (Priority: P2)

As a beginner trainee, I want a minimal single-file exercise (`51`) that fetches a small set of English encyclopedia articles, saves a local snapshot, and answers a Korean question using multilingual semantic search before using the interactive web app (`52`).

**Why this priority**: Trainees need to observe directly that multilingual embeddings match Korean queries to English source passages—and why local snapshots prevent repeated external requests—before that logic is encapsulated in a shared helper.

**Independent Test**: Running `51` fetches or loads a small English snapshot locally, executes a Korean query, and prints matching English excerpts with source titles in one standalone file.

**Acceptance Scenarios**:

1. **Given** a small list of English wine topics, **When** the trainee runs `51`, **Then** the script fetches plain-text summaries, saves a local snapshot, and prints the retrieved article count.
2. **Given** the local snapshot and a Korean query, **When** `51` performs semantic search, **Then** it displays the top matching English passages so the trainee verifies cross-lingual retrieval before `52`.

---

### User Story 3 - Standalone Multi-Format Parsing & Persistent Category Bases (Priority: P3)

As a beginner trainee, I want minimal single-file exercises for persistent category collections (`41`) and multi-format document extraction (`43`) using bundled lightweight sample files before using the corresponding web RAG apps (`42`, `44`).

**Why this priority**: Data-lifecycle isolation and format-specific text extraction are foundational concepts that feel like black boxes when first encountered inside web UI state management.

**Independent Test**: Running `41` verifies category isolation and duplicate-free filename replacement on disk; running `43` prints extracted text previews from bundled `data/samples/` files across supported formats without importing shared domain helpers.

**Acceptance Scenarios**:

1. **Given** two named categories in `41`, **When** a document is updated under the same filename, **Then** stale chunks are replaced and queries scoped to Category A never leak Category B content.
2. **Given** bundled `data/samples/` files for each supported format in `43`, **When** the trainee runs `43`, **Then** readable text previews are printed for each supported format, along with clear Korean guidance for unsupported legacy formats.

---

### User Story 4 - Minimal Web Chat UI Base & Full Two-Digit Realignment (Priority: P4)

As a beginner trainee, I want a minimal interactive web chat UI base (`31`) that demonstrates message display and conversation state without external LLM or RAG helpers before `32`–`34`, and I want every lesson file numbered cleanly as `[Category][Step]` (`11`–`64`).

**Why this priority**: Separating web UI state mechanics (`31`) from LLM wiring (`32`) and RAG wiring (`33`–`34`) completes the pure Base → Applied → Modular progression across the entire curriculum.

**Independent Test**: Launching `31` opens a working interactive echo/rule-based chat web UI using only conversation state; all lesson scripts `11`–`64` compile and display consistent `[이전 단계]` / `[이번 단계]` / `[다음 단계]` headers.

**Acceptance Scenarios**:

1. **Given** `31` running in the browser, **When** the trainee sends messages across multiple turns, **Then** the UI preserves and renders the chat history without requiring any LLM API key or vector store, and clearly notes the limitation of rule/echo responses to motivate `32`.
2. **Given** the complete set of renamed and newly added scripts (`11`–`64`), **When** inspecting `README.md` and each script header, **Then** every step number, filename, and transition banner matches sequentially without gaps or `a`/`b` suffixes.

---

### Edge Cases

- What happens if a trainee runs `51` without internet access? It must fall back to an existing local snapshot if present, or fail with a clear Korean message explaining network/User-Agent requirements.
- What happens if a trainee presses Enter without typing a path/query in `43`, `51`, `53`, or `61`? Each interactive prompt must default to a bundled sample file or default Korean prompt so first-time execution succeeds immediately.
- What happens to existing shared helpers and automated tests when `01`–`18` are renumbered to `11`–`64`? Shared helpers and all existing automated tests must remain intact and pass without regression.
- What happens if `41` creates demo categories on disk? It writes to a dedicated demo storage path separate from `42`'s persistent user categories so repeated base practice never clutters the web app's category list.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The curriculum MUST adopt a two-digit `[Category][Step]` numbering scheme (`11`–`15`, `21`–`23`, `31`–`34`, `41`–`44`, `51`–`54`, `61`–`64`) across all lesson scripts, replacing `01`–`18` and `16a`/`16b`.
- **FR-002**: Five new standalone base scripts (`31`, `41`, `43`, `51`, `53`) MUST be created so every new paradigm (Web UI state, Persistent Category Collections, Multi-Format Parsing, Cross-Lingual Encyclopedia Retrieval, Multimodal Vision) has a self-contained base lesson before its applied/modular counterpart (`32`, `42`, `44`, `52`, `54`).
- **FR-003**: Each new base script (`31`, `41`, `43`, `51`, `53`) MUST execute its core workflow directly in a single file without importing the corresponding domain helper module from the shared helper package, and remain concise (roughly 40–120 lines, allowing up to ~120 lines when inline 2-way fallback or image preprocessing is required so readability is preserved) with beginner-friendly Korean comments and `[이전 단계]` / `[이번 단계]` / `[다음 단계]` headers.
- **FR-004**: Lightweight sample files for multi-format parsing (`43`) and food-photo vision (`53`) MUST be bundled in `data/samples/` (reusing existing root tabular/PDF fixtures where appropriate), and interactive `input()` prompts in base scripts MUST default to bundled samples when Enter is pressed.
- **FR-005**: All existing lesson scripts (`01`–`18`, `16a`–`16b`) MUST be renamed to `11`–`64` with updated `[이전 단계]` / `[이번 단계]` / `[다음 단계]` headers, internal body stage-number references, output filenames (`stage61`/`stage62`), and explanations of how modular/applied lessons improve upon their preceding base lesson.
- **FR-006**: `README.md` MUST be updated with the 6-category (`10`s–`60`s) roadmap table, updated document title/prose, and accurate run commands for `11`–`64`.
- **FR-007**: All existing shared helper modules and automated tests MUST remain intact and pass without regression after renumbering and adding base scripts.

### Key Entities

- **Two-Digit Lesson Script (`[1-6][1-5]_*.py`)**: A lesson file whose tens digit identifies the thematic category (`10`s–`60`s) and whose ones digit identifies the sequential step within that category (`1` = base/entry, `2+` = applied/modular).
- **Bundled Sample Fixture (`data/samples/*`)**: Lightweight, reproducible local sample files enabling zero-setup execution of base lessons (`43`, `53`).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of thematic categories (`10`s through `60`s) begin with standalone base foundations before introducing shared domain helper modules or multi-feature integration.
- **SC-002**: Every new standalone base script runs cleanly out of the box using bundled defaults and zero imports from its corresponding domain helper module (`41`, `43`, `51`, `53` via CLI; `31` via interactive web runner).
- **SC-003**: 100% of existing automated tests pass after renumbering `01`–`18` to `11`–`64` and adding the five new base scripts.
- **SC-004**: `README.md` and every lesson script (`11`–`64`) show consistent two-digit numbering and seamless `[이전 단계]` / `[이번 단계]` / `[다음 단계]` transitions.

## Assumptions

- Existing `backup/` reference files and existing `specs/001-*` / `specs/002-*` historical specification records are preserved as-is for auditability and are not retroactively renamed.
- Existing `uv` environment dependencies already cover all formats and capabilities needed for `31`, `41`, `43`, `51`, and `53` without requiring new third-party packages.
