# Implementation Plan: Web, Multimodal, and Voice RAG Curriculum Expansion

**Branch**: `002-multimodal-web-rag-curriculum` | **Date**: 2026-12-01 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/002-multimodal-web-rag-curriculum/spec.md)

**Input**: Feature specification from [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/002-multimodal-web-rag-curriculum/spec.md)

## Summary

Extend the `27_RAG` vocational curriculum from CLI Stages 1–8 to Web, Multi-Format, Multimodal Vision, and Local Korean Voice RAG Stages 9–18 (`09_streamlit_chatbot.py` through `18_voice_rag_chatbot.py`), following a strict "Practice → Experience Limitation → Improved Practice" progression. Reusable parsing, persistent category vector storage, Wikipedia Wine Wiki collection, 2-way Vision invocation (`qwen/qwen3.8-27b` primary / `gemma4:e4b` fallback), and CPU-friendly local Korean TTS (`supertonic` ONNX) live in modular `rag_helpers/` modules verified test-first with real local fixtures.

## Technical Context

**Language/Version**: Python 3.12+ (`uv` / `pyproject.toml`)
**Primary Dependencies**:
- Web UI: `streamlit` (`st.chat_message`, `st.chat_input`, `st.file_uploader`, `st.audio`, `st.session_state`)
- LLM / Vision / RAG: `langchain-core`, `langchain-groq`, `langchain-ollama`, `langchain-chroma`, `langchain-huggingface`, `sentence-transformers` (`BAAI/bge-m3`), `pymupdf` (already installed)
- Multi-Format Parsing: `beautifulsoup4` (`.html`), `python-pptx` (`.pptx`), `openpyxl` (`.xlsx`, already installed), `pymupdf` (`.pdf`), stdlib + `MarkdownHeaderTextSplitter` (`.txt`, `.md`)
- Image Processing & HTTP: `Pillow` (resize oversized food images to <=1024px), `requests` (Wikipedia Action API with compliant `User-Agent`)
- Local Korean TTS: `supertonic` (ONNX Runtime, ~99M params, native `ko` support, CPU-only, stdlib `wave` + `io.BytesIO` for WAV bytes)
**Storage**: Local filesystem (`data/wine_wiki_articles.json`, `chroma_db_categories/`, `chroma_db_wine/`, `outputs/*.wav`)
**Testing**: `pytest` (`uv run pytest`) with real local fixtures (no mocks in lab code; integration marker for live external APIs)
**Target Platform**: Authoring on Ubuntu 26.10 (Intel N100 CPU); Classroom execution on Windows 10 (Intel i7-4770, 16GB RAM, GTX 960 2GB VRAM)
**Project Type**: Sequential educational Python scripts + shared helper library (`rag_helpers/`) + Streamlit web apps
**Performance Goals**: Local Korean TTS real-time factor (RTF) < 1.0 on desktop CPU; Vision image resize <=1024px max dimension to minimize token/VRAM usage
**Constraints**: Pure Python or prebuilt ONNX/binary wheels for Windows 10 (no C++ build toolchain required); <=2GB VRAM footprint; offline-resilient Wine Wiki snapshot included
**Scale/Scope**: 10 new sequential lesson scripts (Stages 9–18), 4 new helper modules + 1 extended helper module in `rag_helpers/`, 5 automated test suites, and `README.md` roadmap update

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Verification Plan |
| --- | --- | --- |
| **I. Target Audience & Pedagogical Clarity** | PASS | Each stage introduces one capability with `[이전 단계]` / `[이번 단계]` / `[다음 단계]` Korean headers and beginner-friendly inline Korean comments. |
| **II. Evidence-Based Decisions (NON-NEGOTIABLE)** | PASS | Official docs/PyPI verified via `search_web` for `supertonic`, `python-pptx`, `beautifulsoup4`, `streamlit`, LangChain `ChatGroq`/`ChatOllama` Vision, and Wikipedia Action API (`research.md`). |
| **III. Authentic Implementation (NON-NEGOTIABLE)** | PASS | Real parsers, real Chroma collections, pre-fetched real English Wikipedia articles + live API collector, real `supertonic` ONNX synthesis, and real local fixtures in `tests/fixtures/`. |
| **IV. Pragmatic TDD** | PASS | All modular `rag_helpers/` (`document_parsers`, `category_store`, `wine_wiki`, `tts_service`, Vision helpers in `llm_provider`) will have failing `pytest` tests written before implementation; thin Streamlit/lesson scripts verified via real execution. |
| **V. Multilingual & Pedagogical Code Standards** | PASS | English identifiers/syntax; plain-Korean comments in lab/test code; English technical prose in specs/plans/contracts. |

## Project Structure

### Documentation (this feature)

```text
specs/002-multimodal-web-rag-curriculum/
├── plan.md                                 # This file
├── research.md                             # Phase 0 research decisions & evidence
├── data-model.md                           # Entities, metadata schemas, state rules
├── quickstart.md                           # End-to-end validation & launch guide
├── contracts/
│   └── rag_helpers_contracts.md            # Public signatures & behavior contracts
└── tasks.md                                # Generated later by /speckit-tasks
```

### Source Code (repository root)

```text
27_RAG/
├── 09_streamlit_chatbot.py                 # Stage 9: Basic Streamlit Web Chatbot
├── 10_streamlit_rag_chatbot.py             # Stage 10: Streamlit RAG Chatbot
├── 11_web_doc_upload_rag.py                # Stage 11: Session-Isolated Web Upload RAG
├── 12_category_rag_chatbot.py              # Stage 12: Category/Collection Persistent RAG
├── 13_multiformat_rag_chatbot.py           # Stage 13: Multi-Format Ingestion RAG
├── 14_wine_wiki_rag.py                     # Stage 14: Wine Wiki Collection & Cross-Lingual RAG
├── 15_wine_sommelier_vision_rag.py         # Stage 15: Food-Photo Vision + Wine Wiki Sommelier
├── 16_local_korean_tts.py                  # Stage 16: Local Korean TTS Basics
├── 17_voice_chatbot.py                     # Stage 17: Voice-Enabled Basic Web Chatbot
├── 18_voice_rag_chatbot.py                 # Stage 18: Voice-Enabled RAG Web Chatbot
├── data/
│   └── wine_wiki_articles.json             # Pre-fetched real English Wikipedia wine/pairing snapshot
├── rag_helpers/
│   ├── llm_provider.py                     # Extended with 2-way Vision fallback & image resize/encode
│   ├── rag_utils.py                        # Existing shared chunking/prompt helpers
│   ├── document_parsers.py                 # .txt, .md, .html, .pdf, .pptx, .xlsx + .ppt guidance
│   ├── category_store.py                   # Persistent Chroma category management & idempotent upsert
│   ├── wine_wiki.py                        # Wikipedia API collector + local snapshot loader
│   └── tts_service.py                      # Text sanitization + supertonic ONNX Korean TTS
├── tests/
│   ├── fixtures/                           # Real sample .txt/.md/.html/.pdf/.pptx/.xlsx/.ppt + images
│   ├── test_document_parsers.py
│   ├── test_category_store.py
│   ├── test_wine_wiki.py
│   ├── test_vision_provider.py
│   └── test_tts_service.py
└── README.md                               # Updated Korean learner roadmap for Stages 1–18
```

**Structure Decision**: Keep the flat numbered lesson script convention at repository root (`09_*.py` .. `18_*.py`) established by Stages 1–8, while placing all reusable, TDD-verified logic inside `rag_helpers/` and automated tests in `tests/`.

## Complexity Tracking

> No Constitution violations; no complexity deviations required.
