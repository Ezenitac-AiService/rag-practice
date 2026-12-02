---

description: "Task list for README alignment and 25 per-lesson teaching guides under docs/"
---

# Tasks: README Alignment & Per-Lesson Instructor Guides (`docs/`)

**Input**: Design documents from `/specs/004-readme-alignment/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

**Organization**: Tasks are grouped by user story (`US1`–`US4`) so `docs/00_설치와_환경점검.md`, the 24 per-lesson guides, and `README.md` can be built cleanly and verified.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: User story label (`US1`, `US2`, `US3`, `US4`)
- Every task includes exact repository file paths.

---

## Phase 1: Setup

**Purpose**: Create the `docs/` directory structure.

- [x] T001 Create `docs/` directory at repository root for setup and lesson guides

---

## Phase 2: User Story 1 - Setup & Environment Onboarding (`docs/00`) (Priority: P1) 🎯 MVP

**Goal**: Provide a comprehensive Windows 10 + Ubuntu setup and environment verification guide (`docs/00_설치와_환경점검.md`).

**Independent Test**: `docs/00_설치와_환경점검.md` documents hardware criteria, `uv sync` / `uv init`, all 6 environment variables, Ollama setup, and first-run model caching.

- [x] T002 [US1] Write `docs/00_설치와_환경점검.md` covering detailed Windows 10 / Ubuntu hardware criteria, `uv sync` & `uv init --python 3.12` + `uv add`, all 6 `.env` variables, `ollama pull gemma4:e4b`, first-run model downloads, and OS troubleshooting (Diátaxis Tutorial/How-to scope)

---

## Phase 3: User Story 3 - Per-Lesson Guides `11`–`64` (`docs/`) (Priority: P2)

**Goal**: Create all 24 Korean Markdown teaching guides (`docs/11_*.md`–`docs/64_*.md`) following the 8-section schema in `data-model.md` and matching the real `.py` scripts.

**Independent Test**: Every guide (`11`–`64`) contains all 8 required sections, states the exact `.py` filename, and links cleanly to its adjacent guides.

### 10s & 20s Guides (Core RAG & Domain RAG)

- [x] T003 [P] [US3] Write 10s Core RAG guides in `docs/11_환경설정과_LLM단독호출.md`, `docs/12_문서로딩과_청킹.md`, `docs/13_임베딩_벡터변환.md`, `docs/14_코사인유사도_계산.md`, and `docs/15_FAISS_벡터DB.md`
- [x] T004 [P] [US3] Write 20s Domain RAG guides in `docs/21_엑셀표_RAG.md`, `docs/22_기본_PDF_RAG.md`, and `docs/23_현대적_마크다운_PDF_RAG.md`

### 30s & 40s Guides (Web Chatbot, Category Store & Multi-Format)

- [x] T005 [P] [US3] Write 30s Web Chatbot guides in `docs/31_Streamlit_웹UI_기초.md`, `docs/32_Streamlit_기본_웹챗봇.md`, `docs/33_Streamlit_PDF_RAG_챗봇.md`, and `docs/34_세션_문서업로드_RAG.md`
- [x] T006 [P] [US3] Write 40s Category & Multi-Format guides in `docs/41_영구_카테고리_컬렉션_기초.md`, `docs/42_카테고리_영구_RAG_챗봇.md`, `docs/43_다중포맷_문서파싱_기초.md`, and `docs/44_다중포맷_카테고리_RAG_챗봇.md`

### 50s & 60s Guides (Cross-Lingual Wiki, Vision & Voice AI)

- [x] T007 [P] [US3] Write 50s Cross-Lingual & Vision guides in `docs/51_영문위키_교차언어_기초.md`, `docs/52_WineWiki_교차언어_웹RAG.md`, `docs/53_멀티모달_Vision_기초.md` (explicitly noting `53` uses `OLLAMA_MODEL`), and `docs/54_음식사진_와인소믈리에_RAG.md` (explicitly noting `54` uses `OLLAMA_VISION_MODEL`)
- [x] T008 [P] [US3] Write 60s Local Korean TTS & Voice AI guides in `docs/61_로컬_한국어_TTS_기초.md`, `docs/62_로컬_한국어_TTS_모듈화.md`, `docs/63_음성지원_기본_웹챗봇.md`, and `docs/64_음성지원_통합_RAG_챗봇.md`

**Checkpoint**: All 25 `docs/*.md` files exist and link cleanly across categories.

---

## Phase 4: User Stories 2 & 4 - `README.md` Full Rewrite (Priority: P2/P3)

**Goal**: Rewrite `README.md` as the complete curriculum portal with `docs/` links, 6 environment variables, full repository directory map, runtime expectations, and testing guide.

**Independent Test**: Every lesson (`11`–`64`), `docs/` guide (`00`–`64`), helper module, sample directory, and environment variable matches `README.md` with zero broken links.

- [x] T009 [US2] Rewrite `README.md` as a concise portal/reference (Diátaxis boundary): quick setup (`uv sync` / `uv init`), all 6 `.env` variables table (noting `53` uses `OLLAMA_MODEL` vs `54`/`64` `OLLAMA_VISION_MODEL`), repository directory structure map, 6-category 24-stage roadmap table linking every `docs/NN_*.md` guide, and link to `docs/00_설치와_환경점검.md`
- [x] T010 [US4] Ensure `README.md` includes concise first-run model download notes, cross-platform runtime highlights (4MB Base64 Vision, `.ppt` guidance, OS audio playback), and accurate `pytest` verification notes (all 45 tests are offline unit/fixture tests; `integration` marker is reserved in `pyproject.toml`) + `py_compile` command

---

## Phase 5: Polish & Verification

**Purpose**: Verify link integrity, 8-section guide completeness, zero stale stage references, and test suite pass status.

- [x] T011 Run `quickstart.md` link-integrity check across `README.md` and all 25 `docs/*.md` files (`0` broken links)
- [x] T012 Run `quickstart.md` 8-section check on all 24 `docs/[1-6][0-9]_*.md` files, verify zero stale stage references (`01`–`18`, `16a`/`16b`) in `README.md` and `docs/*.md`, and run `uv run pytest -v` (`45 passed`)

---

## Dependencies & Execution Order

- **T001 (`docs/` dir)** → **T002–T008 (`docs/*.md`, parallelizable by category)** → **T009–T010 (`README.md` linking `docs/*.md`)** → **T011–T012 (Verification)**.


---

## Phase 6: Convergence

**Purpose**: Close the single filename mismatch found during `/speckit-converge` verification.

- [x] T013 [US3] Fix incorrect script filenames in `docs/15_FAISS_벡터DB.md` (`15_FAISS_벡터DB.py` → `15_vector_db.py`), `docs/23_현대적_마크다운_PDF_RAG.md` (`23_현대적_마크다운_PDF_RAG.py` → `23_modern_pdf_rag.py`), and `docs/33_Streamlit_PDF_RAG_챗봇.md` (`33_Streamlit_PDF_RAG_챗봇.py` → `33_streamlit_rag_chatbot.py`), then re-run `quickstart.md` `.py` reference verification across all 26 Markdown files
