# Implementation Plan: Stepwise Two-Digit Curriculum Realignment (Base -> Applied -> Modular)

**Branch**: `003-stepwise-base-labs` | **Date**: 2026-12-02 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/003-stepwise-base-labs/spec.md)

**Input**: Feature specification from `/specs/003-stepwise-base-labs/spec.md`

## Summary

Realign the entire 27_RAG curriculum into a six-category, two-digit `[Category][Step]` numbering system (`11`–`15`, `21`–`23`, `31`–`34`, `41`–`44`, `51`–`54`, `61`–`64`), rename the 19 existing scripts cleanly, and add five concise, standalone base scripts (`31`, `41`, `43`, `51`, `53`) backed by lightweight `data/samples/` fixtures so every new paradigm follows **Standalone Base Practice → Applied Integration → Modularization**.

## Technical Context

**Language/Version**: Python 3.12 (`>=3.12`) managed by `uv`  
**Primary Dependencies**: Existing `pyproject.toml` dependencies (`streamlit`, `langchain-chroma`, `langchain-huggingface`, `sentence-transformers`, `faiss-cpu`, `pymupdf`, `python-pptx`, `beautifulsoup4`, `openpyxl`, `pandas`, `requests`, `pillow`, `langchain-groq`, `langchain-ollama`, `supertonic`, `python-dotenv`) — no new packages required  
**Storage**: Local file system (`data/samples/`, `data/wine_wiki_articles.json`, `chroma_db_category_base/`, `chroma_db_categories/`, `chroma_db_wine/`, `outputs/`)  
**Testing**: `pytest` (`uv run pytest -v`, 45 existing tests) + `py_compile` + CLI smoke execution for each new base script  
**Target Platform**: Windows 10 (i7-4770 / 16GB RAM / GTX 960 2GB VRAM, CPU-compatible) & Ubuntu Desktop 26.10  
**Project Type**: Stepwise educational Python/Streamlit curriculum repository  
**Performance Goals**: Base scripts start and complete within a few seconds on CPU (excluding first-run HuggingFace/Supertonic model download); `53` resizes images to <=1024px and keeps Base64 payloads under Groq Vision's 4 MB limit before API/Ollama call  
**Constraints**: Base scripts (`31`, `41`, `43`, `51`, `53`) MUST NOT import their corresponding domain helper module from `rag_helpers/`; `41` MUST isolate demo storage in `chroma_db_category_base/`; `51` MUST use `Chroma` (matching `52`) and send a Wikimedia-compliant `User-Agent` header; all code comments and `[이전 단계]`/`[이번 단계]`/`[다음 단계]` banners MUST be beginner-friendly Korean per Constitution v1.1.3  
**Scale/Scope**: 24 lesson scripts (`11`–`64`), 5 `data/samples/` fixture files, `README.md`, `.gitignore`

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Target Audience & Pedagogical Clarity**: PASS — Every new base script (`31`, `41`, `43`, `51`, `53`) isolates one concept in a short, readable file with Korean comments and `[이전/이번/다음 단계]` banners before introducing `rag_helpers/` abstraction.
- **II. Evidence-Based Decisions**: PASS — Verified zero existing references to `01_`–`18_` in `tests/` and `rag_helpers/`; verified all required libraries already exist in `pyproject.toml`; verified `data/wine_wiki_articles.json` already exists.
- **III. Authentic Implementation**: PASS — Base scripts execute real `Chroma`, `python-pptx`/`BeautifulSoup`/`pymupdf`/`openpyxl`, Wikipedia API + `BAAI/bge-m3`, and Groq/Ollama Vision calls without mocks or hardcoding.
- **IV. Pragmatic TDD**: PASS — Existing 45 `rag_helpers/` unit tests remain untouched and re-verified; new thin procedural base scripts are verified via `py_compile` and real execution inspection.
- **V. Multilingual Standards**: PASS — English specs/plans/identifiers, detailed Korean user-facing comments and conversation responses.

## Project Structure

### Documentation (this feature)

```text
specs/003-stepwise-base-labs/
├── plan.md              # This file
├── research.md          # Phase 0: 01..18 -> 11..64 mapping & audit
├── data-model.md        # Phase 1: Two-digit taxonomy, samples, storage isolation
├── quickstart.md        # Phase 1: Run & verification commands
└── tasks.md             # Phase 2: Created by /speckit-tasks
```

### Source Code (repository root)

```text
11_settings_and_llm.py ... 15_vector_db.py          # 10s: Core RAG Fundamentals (renamed from 01-05)
21_tabular_rag.py ... 23_modern_pdf_rag.py          # 20s: Domain RAG & Modern PDF (renamed from 06-08)
31_streamlit_ui_base.py                             # 30s: NEW Web Chat UI Base
32_streamlit_chatbot.py ... 34_web_doc_upload_rag.py# 30s: Web Chatbot -> RAG (renamed from 09-11)
41_category_store_base.py                           # 40s: NEW Persistent Category Collection Base
42_category_rag_chatbot.py                          # 40s: Category Web RAG (renamed from 12)
43_multiformat_parser_base.py                       # 40s: NEW Multi-Format Parsing Base
44_multiformat_rag_chatbot.py                       # 40s: Multi-Format Web RAG (renamed from 13)
51_wine_wiki_base.py                                # 50s: NEW Cross-Lingual Wine Wiki Base
52_wine_wiki_rag.py                                 # 50s: Wine Wiki Web RAG (renamed from 14)
53_vision_base.py                                   # 50s: NEW Multimodal Vision Base
54_wine_sommelier_vision_rag.py                     # 50s: Vision + Wine RAG Sommelier (renamed from 15)
61_local_korean_tts_base.py ... 64_voice_rag_chatbot.py # 60s: Local Korean TTS & Voice AI (renamed from 16a-18)
data/samples/                                       # NEW lightweight fixtures (.txt, .md, .html, .pptx, sample_food.jpg)
rag_helpers/                                        # Unchanged shared helpers
tests/                                              # Unchanged 45 unit/integration tests
README.md                                           # Updated 6-category roadmap (11-64)
.gitignore                                          # Add chroma_db_category_base/
```

## Implementation Phases

1. **Phase 1 — Rename & Gitignore**: Rename the 19 existing scripts (`01`–`18`, `16a`/`16b`) to `11`–`64` and add `chroma_db_category_base/` to `.gitignore`.
2. **Phase 2 — Bundled Sample Fixtures**: Create lightweight `data/samples/` files (`sample.txt`, `sample.md`, `sample.html`, `sample.pptx`, `sample_food.jpg`).
3. **Phase 3 — Five Standalone Base Scripts**: Implement `31_streamlit_ui_base.py`, `41_category_store_base.py`, `43_multiformat_parser_base.py`, `51_wine_wiki_base.py`, and `53_vision_base.py` without importing their corresponding `rag_helpers/` modules.
4. **Phase 4 — Continuity Headers & Documentation**: Update `[이전 단계]` / `[이번 단계]` / `[다음 단계]` banners and title/step references across all renamed scripts (`11`–`64`) and rewrite the `README.md` roadmap table.
5. **Phase 5 — Verification**: Run `py_compile` across all 24 scripts, smoke-run the new CLI base scripts (`41`, `43`, `51`, `53`, `61`), and run `uv run pytest -v` (`45 passed`).
