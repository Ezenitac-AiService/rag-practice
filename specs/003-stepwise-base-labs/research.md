# Phase 0 Research: Stepwise Two-Digit Curriculum Realignment

**Feature**: `003-stepwise-base-labs`  
**Date**: 2026-12-02

## 1. Complete Renumbering & New Base Lesson Mapping

All 19 existing lesson scripts (`01`–`18`, including `16a`/`16b`) map cleanly into 24 lessons across 6 two-digit categories (`10`s–`60`s):

| New File | Old File / Status | Category | Pedagogical Role |
| --- | --- | --- | --- |
| `11_settings_and_llm.py` | `01_settings_and_llm.py` | 10s: Core RAG | Base (inline 2-way LLM, no `rag_helpers`) |
| `12_chunking.py` | `02_chunking.py` | 10s: Core RAG | Base (inline PDF load + chunking) |
| `13_embedding.py` | `03_embedding.py` | 10s: Core RAG | Base (inline `BAAI/bge-m3` embedding) |
| `14_similarity.py` | `04_similarity.py` | 10s: Core RAG | Base (inline `numpy` cosine similarity) |
| `15_vector_db.py` | `05_vector_db.py` | 10s: Core RAG | Base (inline `FAISS` save/search) |
| `21_tabular_rag.py` | `06_tabular_rag.py` | 20s: Domain RAG | Applied + Modular (`llm_provider`, `rag_utils`) |
| `22_pdf_rag.py` | `07_pdf_rag.py` | 20s: Domain RAG | Applied + Modular (`PyMuPDFLoader` + `Chroma`) |
| `23_modern_pdf_rag.py` | `08_modern_pdf_rag.py` | 20s: Domain RAG | Applied + Modular (`to_markdown` + header split) |
| `31_streamlit_ui_base.py` | **NEW** | 30s: Web Chatbot | **Base**: Pure `st.chat_message` + `st.session_state` echo/rule chat (no LLM/RAG helpers) |
| `32_streamlit_chatbot.py` | `09_streamlit_chatbot.py` | 30s: Web Chatbot | Applied (`31` UI + 2-way LLM) |
| `33_streamlit_rag_chatbot.py` | `10_streamlit_rag_chatbot.py` | 30s: Web Chatbot | Applied (`32` + pre-indexed `Chroma` RAG) |
| `34_web_doc_upload_rag.py` | `11_web_doc_upload_rag.py` | 30s: Web Chatbot | Applied (`33` + session-isolated `FAISS` upload) |
| `41_category_store_base.py` | **NEW** | 40s: Category & Format | **Base**: Inline `Chroma` collection create/list/replace/query in `chroma_db_category_base/` (no `category_store.py`) |
| `42_category_rag_chatbot.py` | `12_category_rag_chatbot.py` | 40s: Category & Format | Applied + Modular (`CategoryVectorStore` web app) |
| `43_multiformat_parser_base.py` | **NEW** | 40s: Category & Format | **Base**: Inline extraction of `.txt`, `.md`, `.html`, `.pptx`, `.xlsx`, `.pdf` + `.ppt` guidance from `data/samples/` (no `document_parsers.py`) |
| `44_multiformat_rag_chatbot.py` | `13_multiformat_rag_chatbot.py` | 40s: Category & Format | Applied + Modular (`parse_uploaded_bytes` web app) |
| `51_wine_wiki_base.py` | **NEW** | 50s: Cross-Lingual & Vision | **Base**: Inline English Wikipedia API fetch/snapshot (`data/wine_wiki_articles.json`) + Korean query over English `BAAI/bge-m3` embeddings (no `wine_wiki.py`) |
| `52_wine_wiki_rag.py` | `14_wine_wiki_rag.py` | 50s: Cross-Lingual & Vision | Applied + Modular (`wine_wiki.py` web RAG) |
| `53_vision_base.py` | **NEW** | 50s: Cross-Lingual & Vision | **Base**: Inline `Pillow` resize + Base64 URI + 2-way Vision (`qwen/qwen3.8-27b` → `gemma4:e4b`) on `data/samples/sample_food.jpg` (no `llm_provider.py`) |
| `54_wine_sommelier_vision_rag.py` | `15_wine_sommelier_vision_rag.py` | 50s: Cross-Lingual & Vision | Applied + Modular (Vision + Wine Wiki RAG web app) |
| `61_local_korean_tts_base.py` | `16a_local_korean_tts_base.py` | 60s: Voice AI | Base (inline `supertonic.TTS` + `input()` + OS playback) |
| `62_local_korean_tts.py` | `16b_local_korean_tts.py` | 60s: Voice AI | Modular (`tts_service.py` + sanitization + RTF) |
| `63_voice_chatbot.py` | `17_voice_chatbot.py` | 60s: Voice AI | Applied (`32` + `62` voice toggle) |
| `64_voice_rag_chatbot.py` | `18_voice_rag_chatbot.py` | 60s: Voice AI | Final Integrated Voice RAG + Sommelier |

## 2. Dependency & Reference Audit

- **No new PyPI packages required**: Every library used by `31`, `41`, `43`, `51`, and `53` (`streamlit`, `langchain-chroma`, `langchain-huggingface`, `python-pptx`, `beautifulsoup4`, `openpyxl`, `pymupdf`, `requests`, `pillow`, `langchain-groq`, `langchain-ollama`) is already declared in `pyproject.toml` and installed in `.venv`.
- **No test/helper breakage**: `grep` confirmed zero references to `01_`–`18_` or `16a_`/`16b_` inside `tests/` or `rag_helpers/`. All 45 existing tests remain valid without modification.
- **Runtime storage isolation**:
  - `41_category_store_base.py` writes to `chroma_db_category_base/` (to be added to `.gitignore`) so `42_category_rag_chatbot.py` (`chroma_db_categories/`) remains clean.
  - `51_wine_wiki_base.py` reuses `data/wine_wiki_articles.json` (already present in `data/`) so neither `51` nor `52` duplicates Wikipedia downloads when offline or rate-limited.
