# Tasks: Step-by-Step RAG Curriculum

**Input**: Design documents from `/specs/001-step-by-step-rag-curriculum/`

**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/llm_provider_contract.md`, `contracts/lesson_cli_contract.md`, `quickstart.md`

**Tests**: Per Constitution Principle IV and `spec.md` (`FR-007`, `FR-009`), short procedural lesson
scripts (`01`–`05`) are verified by direct execution and output inspection, while shared modular
components (`rag_helpers/llm_provider.py`, `rag_helpers/rag_utils.py`) and capstone integration
helpers (`06`–`07`) follow test-first `pytest` verification with real local fixtures and scrubbed
recorded API responses.

**Organization**: Tasks are grouped by user story (`US1`, `US2`, `US3`) to enable independent
implementation and verification of each increment.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: User story label (`US1`, `US2`, `US3`) for story-phase tasks only
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure & Legacy Backup)

**Purpose**: Install missing dependencies and archive original starter files and pre-built vector
databases per `FR-004` so learners observe fresh DB creation on first run.

- [X] T001 Add `langchain-ollama` and `pymupdf>=2.0` (with native `to_markdown()` / `pymupdf4llm` integration) runtime dependencies and `pytest` dev dependency in `pyproject.toml`
- [X] T002 Move legacy starter scripts (`01_settings.py`, `02_RAG.py`, `03_PDF_RAG.py`) and pre-built vector DB directories (`faiss_car_prices/`, `chroma_db/`) into `backup/`
- [X] T003 [P] Create `rag_helpers/__init__.py` and `tests/fixtures/` directory structure per `plan.md`

---

## Phase 2: Foundational (Environment & Dataset Readiness)

**Purpose**: Verify baseline datasets and local environment prerequisites before authoring lessons.

- [X] T004 Verify `car_prices.xlsx`, `전자정부웹사이트UIUX가이드라인.pdf`, and `.env` presence and confirm `uv run pytest --version` succeeds in repository root

**Checkpoint**: Legacy files archived in `backup/`, dependencies installed, and datasets verified.

---

## Phase 3: User Story 1 - Progressive Single-Concept Lab Modules (Priority: P1) 🎯 MVP

**Goal**: Deliver five standalone, sequential single-concept lessons (`01`–`05`) with clear
intermediate console output, English code identifiers, and plain-Korean inline explanations.

**Independent Test**: Run each of `01_settings_and_llm.py` through `05_vector_db.py` independently
via `uv run python <script>` and verify inspectable intermediate outputs without later stages.

- [X] T005 [US1] Implement Lesson 1 (`01_settings_and_llm.py`) with local environment/package checks (always runs), inline 2-way LLM setup (`ChatGroq` default + `429`/missing-key fallback to `ChatOllama(model="gemma4:e4b")`), private-fact baseline prompt, and Korean pedagogical header/comments per `data-model.md` (`CurriculumLesson.step_number`, `CurriculumLesson.file_name`, `CurriculumLesson.concept_focus`, `CurriculumLesson.requires_llm`, `CurriculumLesson.requires_external_data`) and `contracts/lesson_cli_contract.md`
- [X] T006 [P] [US1] Implement Lesson 2 (`02_chunking.py`) loading `전자정부웹사이트UIUX가이드라인.pdf` via `PyMuPDFLoader`, splitting with `RecursiveCharacterTextSplitter`, filtering whitespace chunks, preserving source metadata (`data-model.md` `CurriculumLesson.file_name`, `CurriculumLesson.concept_focus`, `CurriculumLesson.requires_external_data`, `DocumentChunk.page_content`, `DocumentChunk.metadata`, `DocumentChunk.chunk_size`, `DocumentChunk.chunk_overlap`), and printing chunk counts/previews with graceful missing-file handling
- [X] T007 [P] [US1] Implement Lesson 3 (`03_embedding.py`) converting short Korean/English sentences via `HuggingFaceEmbeddings(model_name="BAAI/bge-m3", normalize_embeddings=True)` and printing vector dimension (`1024`), sample vector slices, and L2 norm per `data-model.md` (`CurriculumLesson.file_name`, `CurriculumLesson.concept_focus`, `EmbeddingVector.text`, `EmbeddingVector.values`, `EmbeddingVector.dimension`)
- [X] T008 [P] [US1] Implement Lesson 4 (`04_similarity.py`) computing `numpy` dot-product cosine similarity between one query and candidate sentences and printing ranked similarity scores per `data-model.md` (`CurriculumLesson.file_name`, `CurriculumLesson.concept_focus`, `SimilarityScore.query_text`, `SimilarityScore.candidate_text`, `SimilarityScore.score`, `SimilarityScore.rank`)
- [X] T009 [P] [US1] Implement Lesson 5 (`05_vector_db.py`) building a fresh local `FAISS` index from `car_prices.xlsx` at `./faiss_car_prices` and executing top-k retrieval without an LLM per `data-model.md` (`CurriculumLesson.file_name`, `CurriculumLesson.concept_focus`, `CurriculumLesson.requires_external_data`, `VectorStoreCollection.store_type`, `VectorStoreCollection.persist_dir`, `VectorStoreCollection.top_k`)
- [X] T010 [US1] Verify Lessons `01`–`05` via direct execution (`uv run python 01_settings_and_llm.py` through `05_vector_db.py`) per `CurriculumLesson.verification_mode` (`execution_inspection`) and confirm `02`–`05` run offline under 5 minutes without external API keys

**Checkpoint**: User Story 1 (MVP) is complete and independently runnable from Lesson 1 to Lesson 5.

---

## Phase 4: User Story 2 - Capstone End-to-End RAG Integration (Priority: P2)

**Goal**: Extract the 2-way LLM fallback and reusable RAG helpers into `rag_helpers/` using
test-first `pytest` verification, then implement Lessons 6, 7, and 8 (`06_tabular_rag.py`,
`07_pdf_rag.py`, `08_modern_pdf_rag.py`).

**Independent Test**: Run `uv run pytest` for all helper unit/boundary/recorded-replay tests, then
execute `06_tabular_rag.py` and `07_pdf_rag.py` to confirm grounded answers and out-of-scope refusals.

### Tests First (TDD — Write Failing Tests Before Implementation)

- [X] T011 [P] [US2] Write failing tests in `tests/test_llm_provider.py` covering `resolve_provider_order`, `is_rate_limit_error`, explicit `LLMProviderConfig.provider_mode` validation, `429` fallback to `LLMProviderConfig.ollama_model` (`gemma4:e4b`), missing-provider error guidance, and scrubbed recorded API response fixtures in `tests/fixtures/` per `contracts/llm_provider_contract.md` and `data-model.md` (`LLMProviderConfig.provider_mode`, `LLMProviderConfig.active_provider`, `LLMInvocationResult.fallback_used`)
- [X] T012 [P] [US2] Write failing tests in `tests/test_rag_utils.py` covering non-whitespace chunk filtering (`DocumentChunk.page_content`), Markdown header-based splitting & metadata preservation (`DocumentChunk.metadata`), tabular row-to-text formatting, context joining, missing-file error handling, and grounded prompt construction using real local sample inputs in `tests/fixtures/`

### Shared Helper Implementation

- [X] T013 [US2] Implement `rag_helpers/llm_provider.py` (`LLMInvocationResult`, `resolve_provider_order`, `is_rate_limit_error`, `invoke_with_fallback`) satisfying `contracts/llm_provider_contract.md` and `data-model.md` (`LLMProviderConfig.provider_mode`, `LLMProviderConfig.groq_model`, `LLMProviderConfig.ollama_model`, `LLMProviderConfig.temperature`, `LLMProviderConfig.active_provider`, `LLMInvocationResult.fallback_used`, `LLMInvocationResult.fallback_reason`) with beginner-friendly Korean comments
- [X] T014 [P] [US2] Implement `rag_helpers/rag_utils.py` (document/chunk filtering, Markdown header-based splitting, metadata preservation, tabular row formatting, context assembly, and grounded RAG prompt template) per `data-model.md` (`DocumentChunk.page_content`, `DocumentChunk.metadata`) with beginner-friendly Korean comments
- [X] T015 [US2] Run `uv run pytest` and confirm all tests in `tests/test_llm_provider.py` and `tests/test_rag_utils.py` pass without mocks or hardcoded answers in `rag_helpers/`

### Capstone Lesson Scripts

- [X] T016 [US2] Implement Lesson 6 (`06_tabular_rag.py`) integrating `car_prices.xlsx`, `FAISS` (reusing `./faiss_car_prices` created in Lesson 5 when present, or building fresh if absent), `rag_helpers/llm_provider.py`, and `rag_helpers/rag_utils.py` per `data-model.md` (`CurriculumLesson.file_name`, `CurriculumLesson.requires_external_data`) with preset queries plus at least one out-of-scope query verifying grounded refusal (`FR-010`, `SC-004`)
- [X] T017 [US2] Implement Lesson 7 (`07_pdf_rag.py`) integrating `전자정부웹사이트UIUX가이드라인.pdf`, `RecursiveCharacterTextSplitter`, fresh `Chroma` persistence at `./chroma_db/`, `rag_helpers/llm_provider.py`, `rag_helpers/rag_utils.py` per `data-model.md` (`CurriculumLesson.file_name`, `CurriculumLesson.requires_external_data`), a sample out-of-scope verification check, and an interactive `q`-to-quit Q&A loop (`FR-010`, `SC-004`)
- [X] T018 [US2] Implement Lesson 8 (`08_modern_pdf_rag.py`) upgrading Lesson 7 with `pymupdf>=2.0` (`doc.to_markdown()`) Markdown extraction and `MarkdownHeaderTextSplitter` (preserving headings and tables into a dedicated `./chroma_db_modern/` collection), `rag_helpers/llm_provider.py`, `rag_helpers/rag_utils.py` per `data-model.md` (`CurriculumLesson.file_name`, `CurriculumLesson.requires_external_data`, `VectorStoreCollection.persist_dir`), plus a side-by-side chunk quality comparison and out-of-scope refusal (`FR-010`, `SC-004`)
- [X] T019 [US2] Verify `06_tabular_rag.py`, `07_pdf_rag.py` (testing `07_pdf_rag.py` non-interactively via piped `stdin` input such as `"질문\nq\n"`), and `08_modern_pdf_rag.py` execution against real datasets and confirm grounded answers, out-of-scope refusals, and graceful missing-file handling

**Checkpoint**: User Story 2 is complete with test-first verified shared helpers and working capstones.

---

## Phase 5: User Story 3 - Beginner-Friendly Explanations & Korean Roadmap (Priority: P3)

**Goal**: Provide a clear Korean learner roadmap (`README.md`) and audit all 8 lessons and helper
modules for beginner-accessible Korean comments, inline technical term definitions, and zero typos.

**Independent Test**: Inspect `README.md` and every `.py` file under the repository root and
`rag_helpers/` to confirm `[이전 단계]` / `[이번 단계]` / `[다음 단계]` headers, plain-Korean
explanations, and accurate setup commands.

- [X] T020 [P] [US3] Write Korean learner roadmap, prerequisites (`uv sync`, `ollama pull gemma4:e4b`, optional `.env` `GROQ_API_KEY`), 8-step learning guide, and backup note in `README.md`
- [X] T021 [US3] Audit `01_settings_and_llm.py` through `08_modern_pdf_rag.py` and `rag_helpers/*.py` against `contracts/lesson_cli_contract.md` and `FR-005`/`FR-008` (English identifiers, beginner-friendly Korean comments, inline term explanations, `[이전 단계]/[이번 단계]/[다음 단계]` headers, zero typos)

**Checkpoint**: User Story 3 is complete; curriculum is self-contained for non-CS-major learners.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final end-to-end validation across tests, lessons, and repository cleanliness.

- [X] T022 Run full `uv run pytest` suite and `quickstart.md` validation checklist after final edits
- [X] T023 Verify repository state (`git status`) ensures legacy files remain in `backup/` and no unintended temporary artifacts or secrets are left in fixtures

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** → **Phase 2 (Foundational)**: Sequential prerequisite for all stories.
- **Phase 3 (US1: Lessons `01`–`05`)**: Depends only on Phase 1–2; forms the standalone **MVP**.
- **Phase 4 (US2: Shared Helpers & Lessons `06`–`08`)**: Can begin after Phase 2 (`T011`–`T012` TDD tests in parallel); `T013`–`T014` depend on `T011`–`T012`; `T016`–`T018` depend on `T013`–`T015`.
- **Phase 5 (US3: `README.md` & Pedagogical Audit)**: `T020` can run after Phase 2; `T021` runs after `US1` and `US2` scripts are written.
- **Phase 6 (Polish)**: Runs after Phases 3–5 complete.

### Parallel Opportunities

- **Within Phase 3 (`US1`)**: `T006`, `T007`, `T008`, `T009` touch separate lesson files (`02`–`05`) and can be authored in parallel.
- **Within Phase 4 (`US2`)**: `T011` and `T012` (failing tests) can be written in parallel; `T013` and `T014` (helper modules) can be implemented in parallel once tests exist.

### Suggested MVP Scope

- **MVP**: Complete **Phases 1–3 (`T001`–`T010`)** to deliver the five foundational single-concept lessons (`01_settings_and_llm.py` through `05_vector_db.py`) and archive legacy files in `backup/`.

---

## Phase 7: Convergence

**Purpose**: Incorporate official Groq API pre-flight model check (`client.models.list()`) and
`retry-after` header-aware delay retry before Ollama fallback per user request and Groq docs.

- [X] T024 Write failing TDD tests in `tests/test_llm_provider.py` covering pre-flight Groq model availability check (`check_groq_model_available` with `(api_key, model)` caching), `retry-after` header extraction (`extract_retry_after_seconds`), short-delay retry success (`<= max_retry_wait_seconds` default `5.0`s via `_sleeper`), and immediate Ollama fallback when `retry-after` exceeds threshold or model is unavailable (`_model_checker`) per `FR-009` and `contracts/llm_provider_contract.md` (`partial`)
- [X] T025 Implement `check_groq_model_available` (via `Groq.models.list()` with per-process `(api_key, model)` caching), `extract_retry_after_seconds` (from `429` `response.headers`), and `max_retry_wait_seconds=5.0` short-backoff retry (plus `_model_checker`/`_sleeper` test hooks; keeping Lesson 1 `01_settings_and_llm.py` inline logic intentionally simple) before Ollama fallback in `rag_helpers/llm_provider.py` with beginner-friendly Korean comments per `FR-009`, `contracts/llm_provider_contract.md`, and `Constitution II` (`partial`)
- [X] T026 Run `uv run pytest -v` and verify `06_tabular_rag.py` executes cleanly with the pre-flight Groq check and fallback logic (`partial`)

---

## Phase 8: Convergence

**Purpose**: Enrich Korean pedagogical comments and inline technical-term explanations across
capstone scripts (`06`–`08`) and shared helpers (`rag_helpers/`) for non-CS-major beginners.

- [X] T027 Enrich `06_tabular_rag.py`, `07_pdf_rag.py`, `08_modern_pdf_rag.py`, `rag_helpers/llm_provider.py`, and `rag_helpers/rag_utils.py` with specific, friendly, beginner-accessible Korean comments explaining why each block exists and defining unavoidable technical terms (`@dataclass`, `as_retriever`, `with`, `EOFError`, caching, `retry-after`, `MarkdownHeaderTextSplitter`) inline per `FR-005` and `Constitution I & V` (`partial`)
- [X] T028 Re-run `uv run pytest -v` and verify comment-enriched scripts execute cleanly without regressions (`partial`)
