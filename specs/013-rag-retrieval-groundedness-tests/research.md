# Research: RAG Similarity Retrieval & Document-Grounded Answer Verification

**Feature**: `013-rag-retrieval-groundedness-tests` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/spec.md)

## Research Summary

### 1. RAG Triad Diagnostic Separation (2025–2026 Industry Standard)

- **Decision**: Structure automated RAG evaluation around the **RAG Triad**—separating **Context Relevance** (retrieval quality), **Groundedness / Faithfulness** (claims supported by retrieved context), and **Answer Relevance** (answering the user's actual query)—rather than relying on a single end-to-end string check.
- **Rationale**: Researched via TruLens, Ragas, and DeepEval evaluation patterns. Separating retrieval from generation ensures that when a test fails, maintainers and learners immediately see whether the retriever failed to fetch relevant chunks, the prompt/LLM ignored the context, or the answer drifted off-topic—and maps each failure to the corresponding curriculum upgrade step (e.g., `23` structure-aware chunking, `41`–`44` category isolation).
- **Alternatives considered**:
  - Single end-to-end LLM answer assertion: Rejected because a strong LLM can guess correct answers from parametric memory even when retrieval returns junk chunks.

### 2. Deterministic CI Retrieval Gates (`Hit Rate@k` & `Recall@k`)

- **Decision**: Implement pure-Python `hit_rate_at_k` and `recall_at_k` evaluators in `rag_helpers/rag_eval.py` and enforce `Hit Rate@k == 1.0` and `Recall@k >= 0.8` on a golden query set across 4 curriculum domains using real local `BAAI/bge-m3` embeddings (`FAISS`, `Chroma`, `CategoryVectorStore`, and `Wine Wiki`), plus negative scoping checks for cross-category isolation.
- **Rationale**: Industry CI best practices for RAG/LLM agents place fast, deterministic retrieval metrics at the base of the evaluation pyramid before non-deterministic generation checks. Reusing a module-scoped `BAAI/bge-m3` embedding fixture keeps execution fast (`~10–15s`) while testing authentic multilingual embeddings.
- **Alternatives considered**:
  - Fake/trigram embeddings for retrieval quality tests: Rejected because trigram hashes cannot test semantic paraphrasing or Korean-to-English cross-lingual retrieval (`51`/`52`).

### 3. Two-Tier Groundedness Verification (Recorded Real-Response + `@pytest.mark.live_llm`)

- **Decision**:
  1. **Offline CI Layer**: Capture real sanitized RAG responses (recorded from actual Groq/Ollama runs on retrieved curriculum chunks, scrubbed of secrets per Constitution Principle III) in `tests/fixtures/rag_grounding_cassettes.json` and verify context-to-answer groundedness, source attribution, and out-of-scope refusal deterministically offline.
  2. **Live Integration Layer**: Mark live end-to-end `invoke_with_fallback` groundedness & refusal tests with `@pytest.mark.live_llm` (registered in `pyproject.toml`), running against real configured Groq/Ollama providers and skipping cleanly if neither is available.
- **Rationale**: Aligns with Constitution Principles III & IV and CI best practices (VCR/cassette playback for deterministic CI + live marker for real-provider verification).
