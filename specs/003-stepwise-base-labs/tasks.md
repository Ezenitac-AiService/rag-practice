---

description: "Task list for stepwise two-digit curriculum realignment (Base -> Applied -> Modular)"
---

# Tasks: Stepwise Two-Digit Curriculum Realignment (Base -> Applied -> Modular)

**Input**: Design documents from `/specs/003-stepwise-base-labs/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

**Organization**: Tasks are grouped by user story (`US1`–`US4`) so each new standalone base lesson and its applied counterpart can be implemented and verified independently.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: User story label (`US1`, `US2`, `US3`, `US4`)
- Every task includes exact repository file paths.

---

## Phase 1: Setup (Shared Sample Fixtures & Gitignore)

**Purpose**: Prepare isolated runtime ignore rules and lightweight sample fixtures in `data/samples/` used by `43` and `53`.

- [ ] T001 Add `chroma_db_category_base/` to `.gitignore` so `41_category_store_base.py` demo storage stays untracked
- [ ] T002 [P] Create lightweight sample text/web/slide fixtures (`data/samples/sample.txt`, `data/samples/sample.md`, `data/samples/sample.html`, `data/samples/sample.pptx`) per `data-model.md`
- [ ] T003 [P] Create a lightweight food sample image `data/samples/sample_food.jpg` (~50–150KB JPEG) using Pillow for `53_vision_base.py` default execution

---

## Phase 2: Foundational (Rename Existing Lessons `01`–`18` to `11`–`64`)

**Purpose**: Establish the clean two-digit `[Category][Step]` file layout before implementing new base scripts and updating continuity headers.

**⚠️ CRITICAL**: Complete all renames before updating cross-stage `[이전 단계]` / `[이번 단계]` / `[다음 단계]` banners and `README.md`.

- [ ] T004 Rename 10s Core RAG scripts (`01_settings_and_llm.py` → `11_settings_and_llm.py`, `02_chunking.py` → `12_chunking.py`, `03_embedding.py` → `13_embedding.py`, `04_similarity.py` → `14_similarity.py`, `05_vector_db.py` → `15_vector_db.py`)
- [ ] T005 [P] Rename 20s Domain RAG scripts (`06_tabular_rag.py` → `21_tabular_rag.py`, `07_pdf_rag.py` → `22_pdf_rag.py`, `08_modern_pdf_rag.py` → `23_modern_pdf_rag.py`)
- [ ] T006 [P] Rename 30s Web Chatbot scripts (`09_streamlit_chatbot.py` → `32_streamlit_chatbot.py`, `10_streamlit_rag_chatbot.py` → `33_streamlit_rag_chatbot.py`, `11_web_doc_upload_rag.py` → `34_web_doc_upload_rag.py`)
- [ ] T007 [P] Rename 40s & 50s Applied scripts (`12_category_rag_chatbot.py` → `42_category_rag_chatbot.py`, `13_multiformat_rag_chatbot.py` → `44_multiformat_rag_chatbot.py`, `14_wine_wiki_rag.py` → `52_wine_wiki_rag.py`, `15_wine_sommelier_vision_rag.py` → `54_wine_sommelier_vision_rag.py`)
- [ ] T008 [P] Rename 60s Voice AI scripts (`16a_local_korean_tts_base.py` → `61_local_korean_tts_base.py`, `16b_local_korean_tts.py` → `62_local_korean_tts.py`, `17_voice_chatbot.py` → `63_voice_chatbot.py`, `18_voice_rag_chatbot.py` → `64_voice_rag_chatbot.py`)

**Checkpoint**: All 19 existing scripts reside at their two-digit target paths (`11`–`64`).

---

## Phase 3: User Story 1 - Standalone Multimodal Vision Base (Priority: P1) 🎯 MVP

**Goal**: Provide a minimal single-file Vision base lesson (`53_vision_base.py`) before the full sommelier web RAG (`54_wine_sommelier_vision_rag.py`).

**Independent Test**: Run `53_vision_base.py` with Enter (selecting `data/samples/sample_food.jpg`) and observe a 2-way Vision response without importing `rag_helpers/llm_provider.py` or launching Streamlit.

- [ ] T009 [US1] Implement standalone `53_vision_base.py` with inline Pillow resize (`<=1024px`) and JPEG compression enforcing Groq's 4 MB Base64 limit, inline 2-way Vision (`qwen/qwen3.8-27b` → `gemma4:e4b`), `input()` defaulting to `data/samples/sample_food.jpg`, and Korean `[이전/이번/다음 단계]` banners
- [ ] T010 [US1] Update header, title, internal stage references, and continuity comments in `54_wine_sommelier_vision_rag.py` to reference `53` (Vision Base) → `54` (Sommelier Web RAG) → `61` (Local Korean TTS)
- [ ] T011 [US1] Verify `53_vision_base.py` via `uv run python -m py_compile 53_vision_base.py` and non-interactive piped execution with `data/samples/sample_food.jpg` (noting Groq key / Ollama fallback availability)

**Checkpoint**: User Story 1 (`53` → `54`) works independently.

---

## Phase 4: User Story 2 - Standalone Cross-Lingual Encyclopedia Base (Priority: P2)

**Goal**: Provide a minimal single-file English Wikipedia + Korean semantic search base (`51_wine_wiki_base.py`) before the web RAG app (`52_wine_wiki_rag.py`).

**Independent Test**: Run `51_wine_wiki_base.py` with Enter (reusing `data/wine_wiki_articles.json`) and observe Korean-to-English `BAAI/bge-m3` retrieval results without importing `rag_helpers/wine_wiki.py`.

- [ ] T012 [US2] Implement standalone `51_wine_wiki_base.py` with inline Wikipedia API fetch (using a Wikimedia-compliant `User-Agent` header) / `data/wine_wiki_articles.json` snapshot reuse, inline `BAAI/bge-m3` + `Chroma` (ephemeral/in-memory, matching `52`) cross-lingual search, `input()` default Korean query, and `[이전/이번/다음 단계]` banners
- [ ] T013 [US2] Update header, title, internal stage references, and continuity comments in `52_wine_wiki_rag.py` to reference `51` (Wiki Base) → `52` (Wine Wiki Web RAG) → `53` (Vision Base)
- [ ] T014 [US2] Verify `51_wine_wiki_base.py` via `uv run python -m py_compile 51_wine_wiki_base.py` and piped execution returning English wine excerpts for a Korean query

**Checkpoint**: User Story 2 (`51` → `52`) works independently.

---

## Phase 5: User Story 3 - Standalone Category Store & Multi-Format Parsing Bases (Priority: P3)

**Goal**: Provide standalone CLI bases for persistent category collections (`41_category_store_base.py`) and multi-format extraction (`43_multiformat_parser_base.py`) before their web counterparts (`42`, `44`).

**Independent Test**: Run `41_category_store_base.py` (verifying isolated `chroma_db_category_base/` creation, idempotent filename replacement, and category-scoped query) and `43_multiformat_parser_base.py` (printing previews from `data/samples/` without importing `rag_helpers/`).

- [ ] T015 [P] [US3] Implement standalone `41_category_store_base.py` demonstrating inline `Chroma` collection creation, filename-based deletion + re-insertion, and isolated query in `chroma_db_category_base/` (no `category_store.py` import)
- [ ] T016 [P] [US3] Implement standalone `43_multiformat_parser_base.py` reading `data/samples/` (`.txt`, `.md`, `.html`, `.pptx`) + `car_prices.xlsx` + `전자정부웹사이트UIUX가이드라인.pdf` inline and demonstrating a `.ppt` extension-check branch with clear Korean conversion guidance (no binary `.ppt` required, no `document_parsers.py` import)
- [ ] T017 [P] [US3] Update header, title, internal stage references, and continuity comments in `42_category_rag_chatbot.py` (`41` → `42` → `43`) and `44_multiformat_rag_chatbot.py` (`43` → `44` → `51`)
- [ ] T018 [US3] Verify `41_category_store_base.py` and `43_multiformat_parser_base.py` via `py_compile` and CLI execution

**Checkpoint**: User Story 3 (`41` → `42`, `43` → `44`) works independently.

---

## Phase 6: User Story 4 - Minimal Web Chat UI Base & Full Two-Digit Continuity (Priority: P4)

**Goal**: Add `31_streamlit_ui_base.py` and align `[이전/이번/다음 단계]` headers across `11`–`34` and `61`–`64`, plus update `README.md`.

**Independent Test**: Syntax-check `31_streamlit_ui_base.py` (and verify no `rag_helpers/` imports) and confirm all 24 scripts (`11`–`64`) and `README.md` show consistent two-digit numbering.

- [ ] T019 [US4] Implement standalone `31_streamlit_ui_base.py` demonstrating `st.chat_message`, `st.session_state`, and `st.chat_input` multi-turn echo/rule chat without LLM or RAG helpers, explicitly highlighting its limitation to motivate `32`
- [ ] T020 [P] [US4] Update `[이전/이번/다음 단계]` banners, page titles, and all internal body stage-number references in `11_settings_and_llm.py` through `34_web_doc_upload_rag.py`
- [ ] T021 [P] [US4] Update `[이전/이번/다음 단계]` banners, page titles, internal stage-number references, and output filenames (`stage61_korean_base.wav`, `stage62_korean_sample.wav`) in `61_local_korean_tts_base.py` through `64_voice_rag_chatbot.py`
- [ ] T022 [US4] Update `README.md` document title (`8단계` → `24단계 / 6대분류`), prose references, 6-category (`10`s–`60`s) two-digit roadmap table (`11`–`64`), and accurate run commands

**Checkpoint**: All 24 lesson scripts (`11`–`64`) and `README.md` are aligned.

---

## Phase 7: Polish & Cross-Cutting Verification

**Purpose**: Verify zero regressions across the entire curriculum and test suite.

- [ ] T023 Run `uv run python -m py_compile [1-6][0-9]_*.py` to verify all 24 lesson scripts compile cleanly
- [ ] T024 Run `uv run pytest -v` to verify all 45 existing automated tests pass without regression
- [ ] T025 Verify `git status` and ensure runtime artifacts (`chroma_db_category_base/`, `outputs/`) are properly ignored and `.env` is untouched

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** → **Phase 2 (Renames)**: Must complete before Phases 3–6 so no filename collisions or stale paths occur.
- **Phases 3, 4, 5, 6 (US1–US4)**: Independent of one another once Phase 2 is complete; can proceed in priority order `P1 → P2 → P3 → P4` or in parallel by file.
- **Phase 7 (Verification)**: Runs after all scripts and `README.md` are updated.

## Parallel Example: User Story 3

```text
T015: Implement 41_category_store_base.py
T016: Implement 43_multiformat_parser_base.py
T017: Update continuity headers in 42_category_rag_chatbot.py and 44_multiformat_rag_chatbot.py
```

## Implementation Strategy

- **MVP First**: Complete Phases 1–2 and Phase 3 (`US1`: `53_vision_base.py`) first to close the largest pedagogical gap immediately, then deliver `US2` (`51`), `US3` (`41`, `43`), and `US4` (`31` + full continuity alignment).
