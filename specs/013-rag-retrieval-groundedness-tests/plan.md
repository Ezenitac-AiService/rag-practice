# Implementation Plan: RAG Similarity Retrieval & Document-Grounded Answer Verification

**Branch**: `013-rag-retrieval-groundedness-tests` | **Date**: 2026-12-03 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/spec.md)  
**Input**: Feature specification from `/specs/013-rag-retrieval-groundedness-tests/spec.md`

## Summary

Implement an industry-standard, two-tier RAG evaluation and regression test suite based on the **RAG Triad** (`Context Relevance`, `Groundedness / Faithfulness`, `Answer Relevance`) and quantitative retrieval metrics (`Hit Rate@k`, `Recall@k`). Add pure-Python evaluation/diagnostic helpers in `rag_helpers/rag_eval.py` (developed TDD-first via `tests/test_rag_eval.py`), record real workspace RAG responses in `tests/fixtures/rag_grounding_cassettes.json`, and build `tests/test_rag_grounding.py` covering real `BAAI/bge-m3` similarity ranking, 4-domain Top-k retrieval gates (`Hit Rate@k == 1.0`, `Recall@k >= 0.8`), category-isolation negative checks, context assembly, offline cassette groundedness/refusal checks, and `@pytest.mark.live_llm` end-to-end tests.

## Technical Context

**Language/Version**: Python 3.12 (`uv` environment)  
**Primary Dependencies**: `pytest>=9.2.0`, `langchain-huggingface` (`BAAI/bge-m3`), `faiss-cpu`, `langchain-chroma`, `rag_helpers/`  
**Storage**: `tests/fixtures/rag_grounding_cassettes.json` (sanitized real-response cassette) + existing `data/` & `car_prices.xlsx`  
**Testing**: `uv run pytest tests/test_rag_eval.py tests/test_rag_grounding.py -v` and full `uv run pytest -v`  
**Target Platform**: Linux and Windows 10 (`uv` Python 3.12)  
**Project Type**: Educational RAG curriculum test & evaluation suite  
**Performance Goals**: Module-scoped `BAAI/bge-m3` fixture keeps offline retrieval + grounding tests fast (`< 30s` total)  
**Constraints**: Must comply with Constitution `v1.2.0` (TDD-first for `rag_eval.py`, authentic real inputs & recorded-response exception without mocking lab code, beginner-friendly Korean comments/diagnosis messages, `live_llm` marker registered in `pyproject.toml`)  
**Scale/Scope**: 5 files (`pyproject.toml`, `rag_helpers/rag_eval.py`, `tests/test_rag_eval.py`, `tests/fixtures/rag_grounding_cassettes.json`, `tests/test_rag_grounding.py`)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Target Audience & Pedagogical Clarity**: PASS — Diagnostic messages explain Triad failures in plain Korean and point to the corresponding curriculum upgrade step (`FR-008`).
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — Grounded in 2025–2026 RAG Triad & CI retrieval metric (`Hit Rate@k`, `Recall@k`) research documented in [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/research.md).
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — Uses real `BAAI/bge-m3` embeddings, real `FAISS`/`Chroma` stores, real curriculum documents, and recorded real API responses (scrubbed of secrets) without mocking lab behavior.
- **IV. Pragmatic Test-Driven Development (TDD)**: PASS — `tests/test_rag_eval.py` written and verified Red before implementing `rag_helpers/rag_eval.py`; live LLM tests separated with `@pytest.mark.live_llm`.
- **V. Multilingual & Pedagogical Code Standards**: PASS — English identifiers/docstrings paired with clear Korean diagnostic strings and beginner comments.

*Post-Phase 1 Re-Check*: All gates remain PASS.

## Project Structure

### Documentation (this feature)

```text
specs/013-rag-retrieval-groundedness-tests/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/
    └── rag-eval-contract.md
```

### Source Code (repository root)

```text
pyproject.toml                                    # Register live_llm pytest marker
rag_helpers/
└── rag_eval.py                                   # hit_rate_at_k, recall_at_k, verify_groundedness, verify_out_of_scope_refusal

tests/
├── fixtures/
│   └── rag_grounding_cassettes.json              # Recorded real RAG responses (21, 44, 52)
├── test_rag_eval.py                              # TDD unit tests for rag_eval.py
└── test_rag_grounding.py                         # Real bge-m3 similarity, 4-domain HitRate/Recall, isolation, cassette & live_llm tests
```

**Structure Decision**: Keep evaluation metrics and Triad diagnostic helpers cleanly isolated in `rag_helpers/rag_eval.py` so both `tests/test_rag_grounding.py` and future lessons can reuse them without cluttering `rag_utils.py`.

## Complexity Tracking

No Constitution violations or extra architectural complexity introduced.
