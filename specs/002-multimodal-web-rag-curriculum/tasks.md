# Tasks: Web, Multimodal, and Voice RAG Curriculum Expansion

**Input**: Design documents from `/specs/002-multimodal-web-rag-curriculum/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/rag_helpers_contracts.md`, `quickstart.md`

**Tests**: Automated `pytest` tests are REQUIRED for all modular helpers in `rag_helpers/` per Constitution Principle IV (Pragmatic TDD) and `FR-008`. Tests MUST be written and observed failing before implementing each helper module.

**Organization**: Tasks are grouped by user story (`US1`–`US4`) to enable independent implementation and testing of each progressive curriculum increment.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: User story label (`US1`, `US2`, `US3`, `US4`) for story phases only
- Every task includes exact target file paths.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Install new dependencies and prepare directories for data and real local test fixtures.

- [X] T001 Add `streamlit`, `beautifulsoup4`, `python-pptx`, `Pillow`, `requests`, and `supertonic` to `pyproject.toml` and sync environment via `uv sync`
- [X] T002 [P] Create `data/` and `tests/fixtures/` directories and update `.gitignore` for generated runtime outputs (`chroma_db_categories/`, `chroma_db_wine/`, `outputs/`) in `.gitignore`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Prepare authentic local test fixtures and confirm baseline Stage 1–8 tests pass before adding Stages 9–18.

**⚠️ CRITICAL**: No user story implementation begins until fixtures and baseline verification are ready.

- [X] T003 [P] Create real local multi-format sample fixtures (`sample.txt`, `sample.md`, `sample.html`, `sample.pdf`, `sample.pptx`, `sample.xlsx`, `legacy_sample.ppt`, `corrupt.pdf`) in `tests/fixtures/`
- [X] T004 [P] Create real local image fixtures (`sample_steak.png`, `sample_non_food.png`) in `tests/fixtures/`
- [X] T005 Run existing baseline test suite (`uv run pytest -m "not integration"`) to confirm `tests/test_llm_provider.py` and `tests/test_rag_utils.py` pass

**Checkpoint**: Foundation ready — user story phases can proceed in priority order (or in parallel).

---

## Phase 3: User Story 1 - Basic Streamlit Web Chatbot & RAG Integration (Priority: P1) 🎯 MVP

**Goal**: Deliver Stages 9 and 10 so learners build a plain Streamlit multi-turn web chatbot first (`09_streamlit_chatbot.py`), observe its lack of private document knowledge, and then connect it to the Chroma PDF RAG pipeline (`10_streamlit_rag_chatbot.py`).

**Independent Test**: Launch `09_streamlit_chatbot.py` with Streamlit to verify multi-turn 2-way LLM chat state, then launch `10_streamlit_rag_chatbot.py` to verify grounded Korean PDF RAG answers with source attribution and out-of-scope refusals.

### Implementation for User Story 1

- [X] T006 [US1] Implement Stage 9 basic Streamlit web chatbot reusing `invoke_with_fallback` with `[이전 단계]` / `[이번 단계]` / `[다음 단계]` Korean headers and `st.session_state` history in `09_streamlit_chatbot.py`
- [X] T007 [US1] Implement Stage 10 Streamlit RAG chatbot with `[이전 단계]`/`[이번 단계]`/`[다음 단계]` Korean headers wired to pre-indexed Chroma PDF knowledge base with source attribution and out-of-scope Korean refusal in `10_streamlit_rag_chatbot.py`

**Checkpoint**: User Story 1 (MVP Stages 9–10) is independently runnable and testable.

---

## Phase 4: User Story 2 - Dynamic Web Document Upload, Category Storage, and Multi-Format Upgrade (Priority: P2)

**Goal**: Deliver Stages 11–13: session-isolated browser upload (`11_web_doc_upload_rag.py`), persistent category/collection management with idempotent re-upload (`12_category_rag_chatbot.py`), and 6-format heterogeneous ingestion with `.ppt`/error guidance (`13_multiformat_rag_chatbot.py`).

**Independent Test**: Run `uv run pytest tests/test_document_parsers.py tests/test_category_store.py`; run Stage 11 for session-isolated upload, Stage 12 for persistent category creation/re-upload replacement, and Stage 13 with all six file formats plus `.ppt` and corrupted inputs.

### Tests for User Story 2 (TDD — Write First, Verify Failure)

- [X] T008 [P] [US2] Write failing tests for `.txt`, `.md`, `.html`, `.pdf`, `.pptx`, `.xlsx`, legacy `.ppt` Korean guidance, empty/corrupt inputs, and metadata tags in `tests/test_document_parsers.py`
- [X] T009 [P] [US2] Write failing tests for category creation, persistence across reload, idempotent same-filename replacement, and scoped retrieval in `tests/test_category_store.py`

### Implementation for User Story 2

- [X] T010 [P] [US2] Implement `parse_uploaded_bytes` and `ParseResult` enforcing `data-model.md` `UploadedDocument.filename`, `UploadedDocument.extension`, `UploadedDocument.raw_bytes`, `MultiFormatChunk.source`, `MultiFormatChunk.file_format`, and `MultiFormatChunk.location` in `rag_helpers/document_parsers.py`
- [X] T011 [P] [US2] Implement `CategoryVectorStore` and `sanitize_collection_name` enforcing `data-model.md` `CategoryCollection.name`, `CategoryCollection.document_count`, `CategoryCollection.sources`, and `MultiFormatChunk.category` in `rag_helpers/category_store.py`
- [X] T012 [US2] Verify `uv run pytest tests/test_document_parsers.py tests/test_category_store.py` passes (Green)
- [X] T013 [US2] Implement Stage 11 session-isolated web document-upload RAG chatbot with `[이전 단계]`/`[이번 단계]`/`[다음 단계]` Korean headers in `11_web_doc_upload_rag.py`
- [X] T014 [US2] Implement Stage 12 persistent category/collection RAG chatbot with `[이전 단계]`/`[이번 단계]`/`[다음 단계]` Korean headers using `CategoryVectorStore` in `12_category_rag_chatbot.py`
- [X] T015 [US2] Implement Stage 13 multi-format RAG upgrade with `[이전 단계]`/`[이번 단계]`/`[다음 단계]` Korean headers using `parse_uploaded_bytes` and `CategoryVectorStore` in `13_multiformat_rag_chatbot.py`

**Checkpoint**: User Story 2 (Stages 11–13) and its helper tests pass independently.

---

## Phase 5: User Story 3 - English Wine Wiki Cross-Lingual RAG & Food-Photo Vision Sommelier (Priority: P3)

**Goal**: Deliver Stages 14–15: reproducible English Wikipedia Wine Wiki collector + pre-fetched local snapshot for Korean-to-English cross-lingual retrieval (`14_wine_wiki_rag.py`), and 2-way Vision food-photo sommelier with non-food refusal (`15_wine_sommelier_vision_rag.py`).

**Independent Test**: Run `uv run pytest tests/test_wine_wiki.py tests/test_vision_provider.py`; run Stage 14 with Korean wine queries against `data/wine_wiki_articles.json`, and run Stage 15 with food and non-food images.

### Tests for User Story 3 (TDD — Write First, Verify Failure)

- [X] T016 [P] [US3] Write failing tests for Wikipedia API request headers (`User-Agent`), snapshot save/load, and `Document` conversion in `tests/test_wine_wiki.py`
- [X] T017 [P] [US3] Write failing tests for image validation, `<=1024px` resizing, base64 data URI formatting, and 2-way Vision fallback order in `tests/test_vision_provider.py`

### Implementation for User Story 3

- [X] T018 [P] [US3] Implement `fetch_wikipedia_articles`, `save_wine_wiki_snapshot`, `load_wine_wiki_snapshot`, and `articles_to_documents` enforcing `data-model.md` `WineWikiEntry.title`, `WineWikiEntry.url`, `WineWikiEntry.extract`, and `WineWikiEntry.fetched_at` in `rag_helpers/wine_wiki.py`
- [X] T019 [P] [US3] Extend `rag_helpers/llm_provider.py` with `prepare_image_data_uri` and `invoke_vision_with_fallback` (`qwen/qwen3.8-27b` primary / `gemma4:e4b` fallback) enforcing `data-model.md` `FoodPairingRequest.image_bytes` and `FoodPairingRequest.user_prompt` in `rag_helpers/llm_provider.py`
- [X] T020 [US3] Generate real pre-fetched English Wikipedia wine & pairing snapshot (`12–15` articles) via `rag_helpers/wine_wiki.py` into `data/wine_wiki_articles.json`
- [X] T021 [US3] Verify `uv run pytest tests/test_wine_wiki.py tests/test_vision_provider.py -m "not integration"` passes (Green)
- [X] T022 [US3] Implement Stage 14 English Wine Wiki collection & Korean-to-English cross-lingual RAG web app with `[이전 단계]`/`[이번 단계]`/`[다음 단계]` Korean headers in `14_wine_wiki_rag.py`
- [X] T023 [US3] Implement Stage 15 Food-Photo Vision + Wine Wiki Sommelier with `[이전 단계]`/`[이번 단계]`/`[다음 단계]` Korean headers enforcing `data-model.md` `VisionAnalysisResult.is_food` and `VisionAnalysisResult.dish_summary` (with polite Korean non-food refusal) in `15_wine_sommelier_vision_rag.py`

**Checkpoint**: User Story 3 (Stages 14–15) and its helper tests pass independently.

---

## Phase 6: User Story 4 - Local Korean TTS Basics, Voice Chatbot, and Voice-Enabled RAG (Priority: P4)

**Goal**: Deliver Stages 16–18: standalone CPU-friendly local Korean TTS (`16_local_korean_tts.py`), voice-enabled basic Streamlit chatbot with auto-voice toggle (`17_voice_chatbot.py`), and voice-enabled RAG + Wine Sommelier chatbot with sidebar mode selector (`18_voice_rag_chatbot.py`).

**Independent Test**: Run `uv run pytest tests/test_tts_service.py`; run Stage 16 to generate a valid `.wav` file on CPU; run Stage 17 and Stage 18 (testing both Category RAG and Wine Sommelier with food-photo upload and auto-voice toggle).

### Tests for User Story 4 (TDD — Write First, Verify Failure)

- [X] T024 [US4] Write failing tests for Markdown/URL/citation stripping, `<=500`-char sentence-boundary truncation, empty/punctuation-only rejection, and valid RIFF/WAVE CPU synthesis in `tests/test_tts_service.py`

### Implementation for User Story 4

- [X] T025 [US4] Implement `sanitize_text_for_tts`, `synthesize_korean_speech`, and `SynthesizedSpeech` via `supertonic` ONNX (`lang="ko"`) enforcing `data-model.md` `SynthesizedSpeech.sanitized_text`, `SynthesizedSpeech.wav_bytes`, `SynthesizedSpeech.sample_rate`, and `SynthesizedSpeech.duration_seconds` in `rag_helpers/tts_service.py`
- [X] T026 [US4] Verify `uv run pytest tests/test_tts_service.py` passes with valid WAV bytes and CPU RTF < 1.0 (Green)
- [X] T027 [US4] Implement Stage 16 standalone local Korean TTS script with `[이전 단계]`/`[이번 단계]`/`[다음 단계]` Korean headers saving `.wav` output and reporting synthesis duration/RTF in `16_local_korean_tts.py`
- [X] T028 [US4] Implement Stage 17 voice-enabled basic Streamlit chatbot with `[이전 단계]`/`[이번 단계]`/`[다음 단계]` Korean headers, auto-voice toggle (default ON), and `st.audio` playback in `17_voice_chatbot.py`
- [X] T029 [US4] Implement Stage 18 voice-enabled RAG web chatbot with `[이전 단계]`/`[이번 단계]`/`[다음 단계]` Korean headers, explicit sidebar mode selector ("문서 카테고리 RAG" vs "와인 소믈리에"), food-photo upload in Sommelier mode, and auto-voice toggle in `18_voice_rag_chatbot.py`

**Checkpoint**: User Story 4 (Stages 16–18) and its helper tests pass independently.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Update learner documentation and validate the complete curriculum and test suite.

- [X] T030 [P] Update Korean learner roadmap with Stages 9–18, Windows 10 & Ubuntu setup notes, and launch commands in `README.md`
- [X] T031 Run full automated unit/fixture test suite (`uv run pytest -m "not integration"`) and verify Stage 16 script execution per `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Starts immediately.
- **Foundational (Phase 2)**: Depends on Phase 1 (`uv sync` and directories). BLOCKS all user stories.
- **User Stories (Phases 3–6)**: All depend on Phase 2 completion.
  - Recommended sequential order for pedagogical verification: `US1 (P1)` → `US2 (P2)` → `US3 (P3)` → `US4 (P4)`.
  - `US2`, `US3`, and `US4` helper modules (`document_parsers.py`, `category_store.py`, `wine_wiki.py`, `tts_service.py`) touch distinct files and can be developed in parallel after Phase 2.
  - Note: `US4` Stage 18 (`18_voice_rag_chatbot.py`) integrates `CategoryVectorStore` (`US2`) and `wine_wiki` + Vision (`US3`), so `T029` runs after `US2` and `US3` helpers are complete.
- **Polish (Phase 7)**: Depends on Phases 3–6 completion.

### Parallel Example: User Story 2

```bash
# Write both TDD test suites in parallel first:
Task: T008 [US2] tests/test_document_parsers.py
Task: T009 [US2] tests/test_category_store.py

# Implement both helper modules in parallel:
Task: T010 [US2] rag_helpers/document_parsers.py
Task: T011 [US2] rag_helpers/category_store.py
```

### Parallel Example: User Story 3

```bash
# Write both TDD test suites in parallel first:
Task: T016 [US3] tests/test_wine_wiki.py
Task: T017 [US3] tests/test_vision_provider.py

# Implement both helper modules in parallel:
Task: T018 [US3] rag_helpers/wine_wiki.py
Task: T019 [US3] rag_helpers/llm_provider.py
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 (Setup) and Phase 2 (Foundational).
2. Complete Phase 3 (`US1`: Stages 9–10).
3. Validate `09_streamlit_chatbot.py` and `10_streamlit_rag_chatbot.py` independently.

### Incremental Delivery

1. Setup + Foundational → Foundation ready.
2. Add `US1` (Stages 9–10) → Web chat + basic RAG MVP.
3. Add `US2` (Stages 11–13) → Upload, persistent categories, and 6-format parsing.
4. Add `US3` (Stages 14–15) → Wine Wiki cross-lingual RAG + Food-Photo Vision Sommelier.
5. Add `US4` (Stages 16–18) → Local Korean CPU TTS + Voice Chat + Voice RAG/Sommelier.
6. Polish (`README.md` + full `pytest` + `quickstart.md` validation).
