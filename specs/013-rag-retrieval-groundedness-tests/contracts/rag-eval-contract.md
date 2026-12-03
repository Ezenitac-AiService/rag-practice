# Contract: RAG Triad & Retrieval Metrics Evaluation

**Feature**: `013-rag-retrieval-groundedness-tests` | **Date**: 2026-12-03

## 1. Retrieval Metrics Contract (`rag_helpers/rag_eval.py`)

- `hit_rate_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float`: Returns `1.0` if any item in `retrieved_ids[:k]` is in `relevant_ids`, else `0.0`.
- `recall_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float`: Returns `len(set(retrieved_ids[:k]) & set(relevant_ids)) / len(set(relevant_ids))` (or `0.0` if `relevant_ids` is empty).

## 2. Groundedness & Refusal Diagnostic Contract

- `verify_groundedness(context_text: str, answer_text: str, required_facts: list[str], *, upgrade_hint: str = "") -> GroundingCheckResult`:
  - Checks that every `fact` in `required_facts` appears in `context_text` (`Context Relevance` failure if missing) AND in `answer_text` (`Groundedness` failure if missing).
  - Checks that `answer_text` is non-empty and not an erroneous refusal (`Answer Relevance` failure if it wrongly refuses an in-scope answer).
- `verify_out_of_scope_refusal(context_text: str, answer_text: str, *, refusal_markers: tuple[str, ...] = ("모른다", "찾을 수 없", "포함되어 있지 않", "없습니다")) -> GroundingCheckResult`:
  - Checks that an out-of-scope query produces at least one refusal marker (`Groundedness` failure if the model hallucinates an answer without refusing).
