# Quickstart & Validation Guide: Stages 9–18

**Feature**: `002-multimodal-web-rag-curriculum` | **Date**: 2026-12-01

## Prerequisites

1. Python 3.12+ with `uv` installed and `.venv` synced:
   ```bash
   uv sync
   ```
2. `.env` configured with `GROQ_API_KEY` (optional if running local Ollama `gemma4:e4b` fallback).
3. For local Ollama fallback: `ollama pull gemma4:e4b`.

## Automated Verification (TDD Suites)

Run all unit & local-fixture tests (no live external API keys required):

```bash
uv run pytest -m "not integration"
```

Run live integration tests when `GROQ_API_KEY` or Ollama is available:

```bash
uv run pytest -m integration
```

## Sequential Lesson Execution

- **Stage 9 (Basic Web Chat)**: `uv run streamlit run 09_streamlit_chatbot.py`
- **Stage 10 (Web RAG Chat)**: `uv run streamlit run 10_streamlit_rag_chatbot.py`
- **Stage 11 (Session Upload RAG)**: `uv run streamlit run 11_web_doc_upload_rag.py`
- **Stage 12 (Category Persistent RAG)**: `uv run streamlit run 12_category_rag_chatbot.py`
- **Stage 13 (Multi-Format RAG)**: `uv run streamlit run 13_multiformat_rag_chatbot.py`
- **Stage 14 (Wine Wiki Cross-Lingual RAG)**: `uv run streamlit run 14_wine_wiki_rag.py`
- **Stage 15 (Food-Photo Vision Sommelier)**: `uv run streamlit run 15_wine_sommelier_vision_rag.py`
- **Stage 16 (Local Korean TTS CLI)**: `uv run python 16_local_korean_tts.py`
- **Stage 17 (Voice Basic Web Chat)**: `uv run streamlit run 17_voice_chatbot.py`
- **Stage 18 (Voice RAG + Sommelier Web Chat)**: `uv run streamlit run 18_voice_rag_chatbot.py`

## Cross-Platform Notes

- **Windows 10 (i7-4770 / 16GB / GTX 960 2GB)** & **Ubuntu 26.10 (N100)**:
  - All document parsers and `supertonic` ONNX TTS run on CPU without C++ compiler toolchains or >2GB GPU VRAM.
  - First run of Stage 16–18 downloads `supertonic` ONNX assets (~400MB) to `~/.cache/supertonic3/`.
