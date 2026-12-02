# Phase 0 Research: README Alignment & Per-Lesson Instructor Guides (`docs/`)

**Feature**: `004-readme-alignment`  
**Date**: 2026-12-02

## 1. Exact Mapping of `docs/*.md` (25 Files) to Lesson Scripts (`11`–`64`)

Modeled after `/home/silverwoods/DEV/CODE/python/21_LLM_API/ollama/docs/`:

| Guide File (`docs/`) | Paired Script / Scope | Category |
| --- | --- | --- |
| `docs/00_설치와_환경점검.md` | `pyproject.toml`, `.env`, `uv`, Ollama | Setup |
| `docs/11_환경설정과_LLM단독호출.md` | `11_settings_and_llm.py` | 10s: Core RAG |
| `docs/12_문서로딩과_청킹.md` | `12_chunking.py` | 10s: Core RAG |
| `docs/13_임베딩_벡터변환.md` | `13_embedding.py` | 10s: Core RAG |
| `docs/14_코사인유사도_계산.md` | `14_similarity.py` | 10s: Core RAG |
| `docs/15_FAISS_벡터DB.md` | `15_vector_db.py` | 10s: Core RAG |
| `docs/21_엑셀표_RAG.md` | `21_tabular_rag.py` | 20s: Domain RAG |
| `docs/22_기본_PDF_RAG.md` | `22_pdf_rag.py` | 20s: Domain RAG |
| `docs/23_현대적_마크다운_PDF_RAG.md` | `23_modern_pdf_rag.py` | 20s: Domain RAG |
| `docs/31_Streamlit_웹UI_기초.md` | `31_streamlit_ui_base.py` | 30s: Web Chatbot |
| `docs/32_Streamlit_기본_웹챗봇.md` | `32_streamlit_chatbot.py` | 30s: Web Chatbot |
| `docs/33_Streamlit_PDF_RAG_챗봇.md` | `33_streamlit_rag_chatbot.py` | 30s: Web Chatbot |
| `docs/34_세션_문서업로드_RAG.md` | `34_web_doc_upload_rag.py` | 30s: Web Chatbot |
| `docs/41_영구_카테고리_컬렉션_기초.md` | `41_category_store_base.py` | 40s: Category & Format |
| `docs/42_카테고리_영구_RAG_챗봇.md` | `42_category_rag_chatbot.py` | 40s: Category & Format |
| `docs/43_다중포맷_문서파싱_기초.md` | `43_multiformat_parser_base.py` | 40s: Category & Format |
| `docs/44_다중포맷_카테고리_RAG_챗봇.md` | `44_multiformat_rag_chatbot.py` | 40s: Category & Format |
| `docs/51_영문위키_교차언어_기초.md` | `51_wine_wiki_base.py` | 50s: Cross-Lingual & Vision |
| `docs/52_WineWiki_교차언어_웹RAG.md` | `52_wine_wiki_rag.py` | 50s: Cross-Lingual & Vision |
| `docs/53_멀티모달_Vision_기초.md` | `53_vision_base.py` | 50s: Cross-Lingual & Vision |
| `docs/54_음식사진_와인소믈리에_RAG.md` | `54_wine_sommelier_vision_rag.py` | 50s: Cross-Lingual & Vision |
| `docs/61_로컬_한국어_TTS_기초.md` | `61_local_korean_tts_base.py` | 60s: Voice AI |
| `docs/62_로컬_한국어_TTS_모듈화.md` | `62_local_korean_tts.py` | 60s: Voice AI |
| `docs/63_음성지원_기본_웹챗봇.md` | `63_voice_chatbot.py` | 60s: Voice AI |
| `docs/64_음성지원_통합_RAG_챗봇.md` | `64_voice_rag_chatbot.py` | 60s: Voice AI |

## 2. Environment Variables Verified in Codebase

| Variable | Default | Scope |
| --- | --- | --- |
| `GROQ_API_KEY` | `""` (empty -> local Ollama fallback) | Cloud Groq text & vision |
| `GROQ_MODEL` | `openai/gpt-oss-120b` | Text LLM (`11`, `21`–`23`, `32`–`34`, `42`, `44`, `52`, `54`, `63`–`64`) |
| `GROQ_VISION_MODEL` | `qwen/qwen3.8-27b` | Vision LLM (`53`, `54`, `64`) |
| `OLLAMA_MODEL` | `gemma4:e4b` | Local text LLM fallback |
| `OLLAMA_VISION_MODEL` | `gemma4:e4b` | Local Vision fallback (`54`, `64`; `53` uses `OLLAMA_MODEL`) |
| `LLM_PROVIDER` | `auto` (`auto` / `groq` / `ollama`) | Provider selection |

## 3. Repository Directory Map Verified in Workspace

- Lesson scripts: `11`–`64` (24 `.py` files at repo root)
- Teaching guides: `docs/` (`00` + `11`–`64`, 25 `.md` files)
- Shared helpers & tests: `rag_helpers/` (`llm_provider.py`, `rag_utils.py`, `category_store.py`, `document_parsers.py`, `wine_wiki.py`, `tts_service.py`), `tests/` (45 unit tests + `integration` marker)
- Data & samples: `car_prices.xlsx`, `전자정부웹사이트UIUX가이드라인.pdf`, `data/samples/`, `data/wine_wiki_articles.json`
- Legacy reference: `backup/`
- Runtime-generated (gitignored): `faiss_car_prices/`, `chroma_db/`, `chroma_db_modern/`, `chroma_db_categories/`, `chroma_db_category_base/`, `chroma_db_wine/`, `outputs/`
