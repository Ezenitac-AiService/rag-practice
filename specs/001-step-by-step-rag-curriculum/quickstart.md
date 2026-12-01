# Quickstart Validation Guide: Step-by-Step RAG Curriculum

**Feature**: `001-step-by-step-rag-curriculum` | **Date**: 2026-12-01

## 1. Prerequisites

1. **Python & Dependencies**:
   ```bash
   uv sync
   ```
2. **LLM Provider Setup (2-Way)**:
   - **Cloud (Default when configured)**: Add `GROQ_API_KEY=...` to `.env`.
   - **Local Fallback (`gemma4:e4b`)**: Install Ollama and pull the model:
     ```bash
     ollama pull gemma4:e4b
     ```
   - Optional override in `.env`: `LLM_PROVIDER=auto` (default), `groq`, or `ollama`.

## 2. Legacy Backup Verification

Confirm original starter files and pre-built vector DB directories are preserved in `backup/` and
removed from the repository root:

- `backup/01_settings.py`, `backup/02_RAG.py`, `backup/03_PDF_RAG.py`
- `backup/faiss_car_prices/`, `backup/chroma_db/`

## 3. Automated Test Verification (Modular Components)

Run offline test-first suite (covers `rag_helpers/llm_provider.py`, chunk filtering, similarity
math, and recorded real-response replay):

```bash
uv run pytest
```

Optional live integration tests (requires configured Groq key or running Ollama):

```bash
uv run pytest -m integration
```

## 4. Sequential Lesson Execution Check

Run each lesson independently in order and verify expected observable output:

```bash
uv run python 01_settings_and_llm.py   # Env check + ungrounded LLM baseline demo
uv run python 02_chunking.py           # PDF/text loading + chunk boundaries & overlap
uv run python 03_embedding.py          # BAAI/bge-m3 vector dimensions (1024) & sample values
uv run python 04_similarity.py         # Direct query-vs-sentence cosine similarity ranking
uv run python 05_vector_db.py          # Fresh FAISS DB creation & top-k retrieval (no LLM)
uv run python 06_tabular_rag.py        # Tabular RAG + out-of-scope refusal
uv run python 07_pdf_rag.py            # Fresh Chroma PDF DB + interactive Q&A ('q' to exit)
uv run python 08_modern_pdf_rag.py     # Modern Markdown PDF parsing (pymupdf4llm) + header chunking
```

Expected result: Lessons `02`–`05` succeed completely offline without paid API keys; Lesson `01`
always completes environment verification; Lessons `01`, `06`, `07`, `08` use Groq by default and
fall back to Ollama `gemma4:e4b` if `GROQ_API_KEY` is missing or Groq returns a `429` rate limit.
