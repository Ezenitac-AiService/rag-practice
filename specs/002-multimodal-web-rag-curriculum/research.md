# Phase 0 Research: Web, Multimodal, and Voice RAG Curriculum Expansion

**Feature**: `002-multimodal-web-rag-curriculum` | **Date**: 2026-12-01

## 1. Local Korean TTS Engine (Windows 10 CPU & Ubuntu N100)

- **Decision**: Use **`supertonic`** (Supertone's ONNX Runtime-based on-device multilingual TTS) with `lang="ko"`, paired with Python standard-library `wave` + `io.BytesIO` for in-memory WAV byte conversion.
- **Rationale**:
  - Runs 100% locally on CPU via prebuilt ONNX Runtime wheels without requiring GPU VRAM (>2GB constraint on GTX 960) or fragile Windows C++ build toolchains (unlike MeCab/G2P-dependent engines).
  - Compact ~99M-parameter model (`auto_download=True` caches ~400MB to `~/.cache/supertonic3/`) with native `ko` support and fast desktop CPU synthesis (RTF < 1.0).
  - Returns a NumPy array (`wav, duration = tts.synthesize(...)`) plus `tts.save_audio(wav, path)` for Stage 16 file output and `wave` + `io.BytesIO` (44.1kHz, 16-bit PCM) for Stage 17–18 `st.audio(wav_bytes, format="audio/wav")`.
- **Alternatives considered**:
  - `edge-tts`: Cloud-dependent (violates offline/local TTS requirement).
  - `piper-tts` / `melotts` / `coqui-tts`: Often require MeCab/espeak-ng system binaries or C++ compilation on Windows 10.

## 2. Multi-Format Document Parsing (Pure Python / Prebuilt Wheels)

- **Decision**:
  - `.txt`: UTF-8/CP949 fallback decoding + `RecursiveCharacterTextSplitter`.
  - `.md`: Existing `split_markdown_with_headers()` in `rag_helpers/rag_utils.py`.
  - `.html`: `beautifulsoup4` (`BeautifulSoup(..., "html.parser")`) stripping `<script>`/`<style>`/`<nav>` tags and extracting clean text.
  - `.pdf`: Existing `pymupdf` (`to_markdown()` + `split_markdown_with_headers()`).
  - `.pptx`: `python-pptx` iterating slides, extracting shape text and speaker notes with `slide` metadata.
  - `.xlsx`: `openpyxl` (already in `pyproject.toml`) iterating sheets and non-empty rows into structured text lines with `sheet` metadata.
  - `.ppt` (legacy binary): Explicit extension check returning a clear Korean guidance message prompting learners to re-save as `.pptx`.
- **Rationale**: `beautifulsoup4` and `python-pptx` distribute universal pure-Python wheels (`py3-none-any.whl`) and `openpyxl`/`pymupdf` are already installed in `pyproject.toml`, ensuring zero C++ compiler issues on Windows 10.
- **Alternatives considered**:
  - `unstructured` / `libreoffice` headless conversion: Heavy system dependencies, fragile on classroom Windows 10 PCs.

## 3. Web Framework & Session/Audio Integration

- **Decision**: Use **`streamlit`** (`st.chat_message`, `st.chat_input`, `st.file_uploader`, `st.audio`, `st.session_state`, `st.sidebar`).
- **Rationale**:
  - Native chat UI primitives require minimal boilerplate for non-CS-major learners.
  - `st.file_uploader` returns `UploadedFile` (`BytesIO` subclass) directly consumable in memory.
  - `st.audio(wav_bytes, format="audio/wav")` renders an inline player directly from in-memory WAV bytes.
- **Alternatives considered**:
  - `gradio`: Less explicit session-state teaching clarity for progressive Stages 9–18.
  - `fastapi` + custom HTML/JS: Too much frontend complexity for beginner Python RAG learners.

## 4. 2-Way Multimodal Vision Architecture

- **Decision**: Extend `rag_helpers/llm_provider.py` with `invoke_vision_with_fallback(...)` using LangChain's standard multimodal `HumanMessage` (`{"type": "text", ...}` and `{"type": "image_url", "image_url": {"url": "data:image/jpeg;base64,..."}}`), targeting Groq `qwen/qwen3.8-27b` (`GROQ_VISION_MODEL` override) primary and local Ollama `gemma4:e4b` fallback. Resize oversized uploaded images with `Pillow` to max 1024px on the longest side (JPEG quality 85) before base64 encoding.
- **Rationale**:
  - Both `ChatGroq` and `ChatOllama` accept identical LangChain `HumanMessage` `image_url` data URIs.
  - Resizing to <=1024px bounds token cost on Groq and memory/VRAM usage on local `gemma4:e4b`.
- **Alternatives considered**: Separate provider-specific REST payloads (duplicates fallback logic).

## 5. English Wine Wiki Collection (Wikipedia Action API)

- **Decision**: Query `https://en.wikipedia.org/w/api.php` (`action=query`, `prop=extracts`, `explaintext=1`, `format=json`) with a descriptive Wikimedia-compliant `User-Agent` header via `requests`, and commit a curated pre-fetched snapshot at `data/wine_wiki_articles.json` (~12–15 real English Wikipedia wine/pairing articles).
- **Rationale**:
  - Wikimedia enforces a strict `User-Agent` policy (default `python-requests` risks HTTP `403`).
  - Committing a real pre-fetched snapshot ensures offline classroom reliability and deterministic tests, while the collector script demonstrates authentic API ingestion.
- **Alternatives considered**: Scraping HTML pages directly (brittle markup) or synthetic wine data (violates Constitution Principle III).
