# Quickstart Validation Guide: RAG Similarity Retrieval & Groundedness Tests

**Feature**: `013-rag-retrieval-groundedness-tests` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/spec.md) | **Contract**: [rag-eval-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/contracts/rag-eval-contract.md)

## Validation Steps

### 1. Run Offline Retrieval & Groundedness Suite

```bash
uv run pytest tests/test_rag_eval.py tests/test_rag_grounding.py -v
```

**Expected Outcome**:
- `rag_eval` unit tests pass (`hit_rate_at_k`, `recall_at_k`, `verify_groundedness`, `verify_out_of_scope_refusal`, Triad failure diagnosis).
- Offline `BAAI/bge-m3` similarity ranking, `Hit Rate@k == 1.0`, `Recall@k >= 0.8` across 4 domains, category-isolation negative check, context assembly, and recorded-cassette groundedness/refusal tests all pass.

### 2. Run Live LLM Groundedness Integration Tests (When Provider Available)

```bash
uv run pytest tests/test_rag_grounding.py -m live_llm -v
```

### 3. Run Full Repository Compile & Regression Check

```bash
uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py && uv run pytest -v
```
