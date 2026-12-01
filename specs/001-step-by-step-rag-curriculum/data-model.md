# Data Model: Step-by-Step RAG Curriculum

**Feature**: `001-step-by-step-rag-curriculum` | **Date**: 2026-12-01

## 1. CurriculumLesson (Conceptual Unit)

Represents one numbered stage in the 7-lesson progression.

| Field | Type | Description | Validation / Rules |
| --- | --- | --- | --- |
| `step_number` | `int` (1–8) | Sequential order in curriculum | Unique, contiguous `1..8` |
| `file_name` | `str` | Runnable Python script filename | `01_*.py` .. `08_*.py` |
| `concept_focus` | `str` | Single primary RAG concept | One core concept per lesson |
| `requires_llm` | `bool` | Whether stage invokes an LLM | `False` for Lessons 2–5; `True` for Lessons 1, 6, 7, 8 |
| `requires_external_data` | `bool` | Whether stage reads repo dataset | `True` for Lessons 2 (sample/PDF), 5–7 |
| `verification_mode` | `enum` | `execution_inspection` \| `tdd_pytest` | Per Constitution Principle IV |

## 2. DocumentChunk

Bounded segment of source text produced in Lesson 2 and Lesson 7.

| Field | Type | Description | Validation / Rules |
| --- | --- | --- | --- |
| `page_content` | `str` | Non-empty chunk text | `page_content.strip() != ""` |
| `metadata` | `dict` | Source filename, page number, row index | Must preserve origin traceability |
| `chunk_size` | `int` | Target maximum characters per chunk | Positive integer (e.g., `500`–`700`) |
| `chunk_overlap` | `int` | Shared characters between adjacent chunks | `0 <= chunk_overlap < chunk_size` |

## 3. EmbeddingVector

Fixed-length numeric representation produced in Lesson 3 and used in Lessons 4–7.

| Field | Type | Description | Validation / Rules |
| --- | --- | --- | --- |
| `text` | `str` | Original input string | Non-empty string |
| `values` | `list[float]` / `np.ndarray` | Dense vector (`BAAI/bge-m3`: 1,024 dims) | Finite floats, L2 norm ≈ `1.0` when normalized |
| `dimension` | `int` | Vector length (`1024`) | Must match across query and corpus |

## 4. SimilarityScore

Quantitative comparison between a query vector and a candidate vector (Lesson 4).

| Field | Type | Description | Validation / Rules |
| --- | --- | --- | --- |
| `query_text` | `str` | Learner/test query | Non-empty |
| `candidate_text` | `str` | Corpus sentence compared | Non-empty |
| `score` | `float` | Cosine similarity / dot product | Range `[-1.0, 1.0]` (typically `[0.0, 1.0]` for normalized text) |
| `rank` | `int` | 1-based descending rank | `1` = highest semantic similarity |

## 5. VectorStoreCollection

Persisted local vector index (Lessons 5, 6, 7).

| Field | Type | Description | Validation / Rules |
| --- | --- | --- | --- |
| `store_type` | `enum` | `faiss` \| `chroma` | `faiss` (tabular), `chroma` (PDF) |
| `persist_dir` | `str` | Local directory path | Created fresh when absent (after backup) |
| `top_k` | `int` | Number of passages retrieved per query | Positive integer (e.g., `3`–`5`) |

## 6. LLMProviderConfig & InvocationResult (Shared 2-Way Module)

Configuration and runtime outcome for `rag_helpers/llm_provider.py` (used in Lessons 6–8; inline equivalent in Lesson 1).

| Field | Type | Description | Validation / Rules |
| --- | --- | --- | --- |
| `provider_mode` | `enum` | `auto` \| `groq` \| `ollama` | From `LLM_PROVIDER` env var (default `auto`) |
| `groq_model` | `str` | Cloud model name | Default `"openai/gpt-oss-120b"` (overridable via `GROQ_MODEL`) |
| `ollama_model` | `str` | Local fallback model tag | Default `"gemma4:e4b"` |
| `temperature` | `float` | Sampling temperature | Default `0.0` for grounded RAG |
| `active_provider` | `enum` | `groq` \| `ollama` | Provider that actually served the response |
| `fallback_used` | `bool` | Whether Groq failed/rate-limited -> Ollama | `True` on `429`/missing key fallback |
| `fallback_reason` | `str \| None` | Human-readable Korean reason | Printed for learner visibility |
