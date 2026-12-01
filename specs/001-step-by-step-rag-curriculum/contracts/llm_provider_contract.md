# Contract: 2-Way LLM Provider Module (`rag_helpers/llm_provider.py`)

**Feature**: `001-step-by-step-rag-curriculum` | **Date**: 2026-12-01

## Purpose

Provides a unified, beginner-friendly 2-way LLM invocation interface supporting cloud Groq API
(`openai/gpt-oss-120b`, overridable via `GROQ_MODEL`) and local Ollama (`gemma4:e4b`), with
pre-flight model availability checking, `retry-after` short-backoff retry, and automatic fallback
when `GROQ_API_KEY` is missing, the model is unavailable, or Groq free-tier rate limits
(`429 Too Many Requests`) are hit.

- **Lesson 1 (`01_settings_and_llm.py`)**: Implements a simplified selection and fallback flow
  **inline** so Day 1 learners see how 2-way fallback works without extra boilerplate (`FR-009`).
- **Lessons 6, 7 & 8 (`06_tabular_rag.py`, `07_pdf_rag.py`, `08_modern_pdf_rag.py`)**: Import and
  use this shared module.

## Public Interface

```python
@dataclass(frozen=True)
class LLMInvocationResult:
    content: str
    provider: Literal["groq", "ollama"]
    fallback_used: bool
    fallback_reason: str | None = None
```

### `resolve_provider_order(provider_mode: str | None, groq_api_key: str | None) -> list[Literal["groq", "ollama"]]`

- `provider_mode` normalized (`strip().lower()`), defaulting to `"auto"` if `None` or empty.
- Invalid `provider_mode` (not in `{"auto", "groq", "ollama"}`) MUST raise `ValueError` with a clear Korean explanation.
- `"groq"`: returns `["groq"]` (explicit cloud only; fails clearly if key missing).
- `"ollama"`: returns `["ollama"]` (explicit local only).
- `"auto"`:
  - If `groq_api_key` is non-empty: returns `["groq", "ollama"]`.
  - If `groq_api_key` is missing/empty: returns `["ollama"]`.

### `is_rate_limit_error(exc: Exception) -> bool`

- Returns `True` when `exc` represents an HTTP `429` / rate-limit error (e.g., `groq.RateLimitError`
  or status code `429` / `"rate_limit"` in error metadata).

### `check_groq_model_available(groq_api_key: str, groq_model: str, *, use_cache: bool = True) -> bool`

- Queries `Groq(api_key=...).models.list()` (`GET /openai/v1/models`) to verify whether
  `groq_model` is active for the configured API key.
- Caches positive/negative availability per `(groq_api_key, groq_model)` within the process when
  `use_cache=True` to avoid repeated network calls across multi-query loops.

### `extract_retry_after_seconds(exc: Exception) -> float | None`

- Reads the `retry-after` header from a `429` exception's `response.headers` (case-insensitive)
  and returns a non-negative `float`, or `None` if absent/unparseable.

### `invoke_with_fallback(prompt_input: Any, *, temperature: float = 0.0, provider_mode: str | None = None, groq_api_key: str | None = None, groq_model: str = "openai/gpt-oss-120b", ollama_model: str = "gemma4:e4b", max_retry_wait_seconds: float = 5.0, _caller: Callable[..., str] | None = None, _model_checker: Callable[[str, str], bool] | None = None, _sleeper: Callable[[float], None] | None = None) -> LLMInvocationResult`

- When `groq` is selected in `"auto"` mode, checks `check_groq_model_available` first (unless
  bypassed in offline `_caller` tests without `_model_checker`); if unavailable, falls back
  immediately to `ollama`.
- If `groq` raises a `429` rate-limit error and `extract_retry_after_seconds(exc)` is present and
  `<= max_retry_wait_seconds` (default `5.0`s), waits once via `time.sleep` (or `_sleeper`) and
  retries `groq` once before falling back to `ollama`.
- If `retry-after` exceeds `max_retry_wait_seconds` or retry fails, logs a clear Korean notice and
  automatically invokes `ollama` (`gemma4:e4b`).
- If all configured providers fail, raises `RuntimeError` containing a beginner-friendly Korean setup
  guide (how to set `GROQ_API_KEY` in `.env` or run `ollama pull gemma4:e4b`).
