# Data Model: RAG Similarity Retrieval & Document-Grounded Answer Verification

**Feature**: `013-rag-retrieval-groundedness-tests` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/013-rag-retrieval-groundedness-tests/spec.md)

## Entities

### 1. Retrieval Golden Case (`GoldenQueryCase`)

Represents a verifiable retrieval test case against a real curriculum corpus.

| Field | Constraint | Notes |
| --- | --- | --- |
| `domain` | One of `"tabular"`, `"uploaded_docs"`, `"category_isolated"`, `"cross_lingual"` | Covers `>= 4` domains (`SC-001`) |
| `query` | Non-empty Korean query string | Includes semantic paraphrase / cross-lingual phrasing |
| `expected_doc_ids` | Non-empty `list[str]` | Ground-truth relevant chunk/source identifiers |
| `k` | `int >= 1` (typically `3` or `4`) | Top-k cutoff |
| `min_hit_rate` | `1.0` | `Hit Rate@k` gate |
| `min_recall` | `>= 0.8` | `Recall@k` gate |

### 2. Grounding Check Result (`GroundingCheckResult`)

Diagnostic output returned by `verify_groundedness` and `verify_out_of_scope_refusal` in `rag_helpers/rag_eval.py`.

| Field | Constraint | Notes |
| --- | --- | --- |
| `passed` | `bool` | `True` only when all required Triad legs pass |
| `failed_leg` | `None` or `"Context Relevance" | "Groundedness" | "Answer Relevance"` | Pinpoints exact RAG Triad failure (`FR-008`) |
| `diagnosis` | Plain-Korean diagnostic string | Explains what failed and points to the curriculum upgrade step |
| `missing_from_context` | `list[str]` | Facts absent from retrieved chunks |
| `missing_from_answer` | `list[str]` | Context-supported facts missing from generated answer |

### 3. Recorded Grounding Cassette (`tests/fixtures/rag_grounding_cassettes.json`)

Sanitized real RAG run records (`query`, `retrieved_contexts`, `answer`, `sources`, `is_out_of_scope`, `required_facts`) captured from actual workspace LLM execution with zero secrets.
