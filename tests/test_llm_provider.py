"""Test-first (TDD) suite for rag_helpers.llm_provider using real fixtures."""

import json
from pathlib import Path
import pytest

from rag_helpers.llm_provider import (
    LLMInvocationResult,
    check_groq_model_available,
    extract_retry_after_seconds,
    is_rate_limit_error,
    invoke_with_fallback,
    resolve_provider_order,
)

FIXTURES_DIR = Path(__file__).parent / "fixtures"


class RecordedRateLimitError(Exception):
    """Exception reconstructed from a scrubbed recorded Groq 429 payload."""

    def __init__(self, status_code: int, message: str) -> None:
        super().__init__(message)
        self.status_code = status_code


def _load_fixture(filename: str) -> dict:
    return json.loads((FIXTURES_DIR / filename).read_text(encoding="utf-8"))


# 1. 제공자 우선순위 결정(resolve_provider_order) 단위 및 경계값 테스트
def test_resolve_provider_order_auto_with_groq_key() -> None:
    assert resolve_provider_order("auto", "gsk_test_key") == ["groq", "ollama"]
    assert resolve_provider_order(None, "gsk_test_key") == ["groq", "ollama"]
    assert resolve_provider_order("  ", "gsk_test_key") == ["groq", "ollama"]


def test_resolve_provider_order_auto_without_groq_key() -> None:
    assert resolve_provider_order("auto", None) == ["ollama"]
    assert resolve_provider_order("auto", "   ") == ["ollama"]


def test_resolve_provider_order_explicit_modes() -> None:
    assert resolve_provider_order("groq", "gsk_test_key") == ["groq"]
    assert resolve_provider_order("OLLAMA", "gsk_test_key") == ["ollama"]


def test_resolve_provider_order_invalid_mode_raises_value_error() -> None:
    with pytest.raises(ValueError, match="LLM_PROVIDER"):
        resolve_provider_order("openai", "gsk_test_key")


# 2. Groq 429 한도 초과 감지(is_rate_limit_error) 테스트
def test_is_rate_limit_error_from_recorded_429_fixture() -> None:
    payload = _load_fixture("recorded_groq_429.json")
    err = RecordedRateLimitError(payload["status_code"], payload["message"])
    assert is_rate_limit_error(err) is True


def test_is_rate_limit_error_false_for_unrelated_error() -> None:
    assert is_rate_limit_error(ValueError("invalid prompt")) is False


# 3. 기록된 실제 응답(Recorded Replay) 기반 2-way 폴백 동작 테스트
def test_invoke_with_fallback_uses_groq_when_available() -> None:
    groq_ok = _load_fixture("recorded_groq_response.json")

    def replay_caller(provider: str, model_name: str, _prompt_input: object, _temp: float) -> str:
        assert provider == "groq"
        assert model_name == "openai/gpt-oss-120b"
        return groq_ok["content"]

    result = invoke_with_fallback(
        "아반떼 제조사는?",
        provider_mode="auto",
        groq_api_key="gsk_recorded",
        _caller=replay_caller,
    )
    assert isinstance(result, LLMInvocationResult)
    assert result.provider == "groq"
    assert result.fallback_used is False
    assert result.fallback_reason is None
    assert result.content == groq_ok["content"]


def test_invoke_with_fallback_switches_to_ollama_on_recorded_429() -> None:
    groq_429 = _load_fixture("recorded_groq_429.json")
    ollama_ok = _load_fixture("recorded_ollama_response.json")

    def replay_caller(provider: str, model_name: str, _prompt_input: object, _temp: float) -> str:
        if provider == "groq":
            raise RecordedRateLimitError(groq_429["status_code"], groq_429["message"])
        assert provider == "ollama"
        assert model_name == "gemma4:e4b"
        return ollama_ok["content"]

    result = invoke_with_fallback(
        "문서에 없는 질문",
        provider_mode="auto",
        groq_api_key="gsk_recorded",
        _caller=replay_caller,
    )
    assert result.provider == "ollama"
    assert result.fallback_used is True
    assert result.fallback_reason is not None
    assert "429" in result.fallback_reason or "한도" in result.fallback_reason
    assert result.content == ollama_ok["content"]


def test_invoke_with_fallback_raises_helpful_error_when_all_providers_fail() -> None:
    def failing_caller(provider: str, _model: str, _prompt: object, _temp: float) -> str:
        raise RuntimeError(f"{provider} connection failed")

    with pytest.raises(RuntimeError, match="ollama pull gemma4:e4b"):
        invoke_with_fallback(
            "테스트",
            provider_mode="auto",
            groq_api_key=None,
            _caller=failing_caller,
        )


class RecordedHTTPResponse:
    """Minimal HTTP response object carrying headers from a recorded 429 payload."""

    def __init__(self, headers: dict[str, str]) -> None:
        self.headers = headers


class RecordedRateLimitWithHeadersError(RecordedRateLimitError):
    """429 error with response.headers for retry-after extraction tests."""

    def __init__(self, status_code: int, message: str, headers: dict[str, str]) -> None:
        super().__init__(status_code, message)
        self.response = RecordedHTTPResponse(headers)


def test_extract_retry_after_seconds_from_headers() -> None:
    err = RecordedRateLimitWithHeadersError(429, "rate limit", {"Retry-After": "2.5"})
    assert extract_retry_after_seconds(err) == 2.5
    assert extract_retry_after_seconds(ValueError("no response")) is None


def test_check_groq_model_available_caches_per_key_and_model() -> None:
    calls = 0

    def fake_lister(_api_key: str) -> list[str]:
        nonlocal calls
        calls += 1
        return ["openai/gpt-oss-120b", "openai/gpt-oss-20b"]

    assert check_groq_model_available("gsk_cache_test", "openai/gpt-oss-120b", _model_lister=fake_lister) is True
    assert check_groq_model_available("gsk_cache_test", "openai/gpt-oss-120b", _model_lister=fake_lister) is True
    assert calls == 1
    assert check_groq_model_available("gsk_cache_test", "missing-model", _model_lister=fake_lister) is False


def test_invoke_with_fallback_retries_groq_on_short_retry_after() -> None:
    groq_ok = _load_fixture("recorded_groq_response.json")
    attempts = 0
    slept: list[float] = []

    def replay_caller(provider: str, _model: str, _prompt: object, _temp: float) -> str:
        nonlocal attempts
        assert provider == "groq"
        attempts += 1
        if attempts == 1:
            raise RecordedRateLimitWithHeadersError(429, "TPM limit", {"retry-after": "1.5"})
        return groq_ok["content"]

    result = invoke_with_fallback(
        "아반떼 제조사는?",
        provider_mode="auto",
        groq_api_key="gsk_recorded",
        max_retry_wait_seconds=5.0,
        _caller=replay_caller,
        _model_checker=lambda _k, _m: True,
        _sleeper=slept.append,
    )
    assert attempts == 2
    assert slept == [1.5]
    assert result.provider == "groq"
    assert result.fallback_used is False
    assert result.content == groq_ok["content"]


def test_invoke_with_fallback_skips_wait_and_uses_ollama_when_retry_after_too_long() -> None:
    ollama_ok = _load_fixture("recorded_ollama_response.json")
    slept: list[float] = []

    def replay_caller(provider: str, _model: str, _prompt: object, _temp: float) -> str:
        if provider == "groq":
            raise RecordedRateLimitWithHeadersError(429, "TPD limit", {"retry-after": "30"})
        return ollama_ok["content"]

    result = invoke_with_fallback(
        "질문",
        provider_mode="auto",
        groq_api_key="gsk_recorded",
        max_retry_wait_seconds=5.0,
        _caller=replay_caller,
        _model_checker=lambda _k, _m: True,
        _sleeper=slept.append,
    )
    assert slept == []
    assert result.provider == "ollama"
    assert result.fallback_used is True


def test_invoke_with_fallback_falls_back_immediately_when_groq_model_unavailable() -> None:
    ollama_ok = _load_fixture("recorded_ollama_response.json")
    called_providers: list[str] = []

    def replay_caller(provider: str, _model: str, _prompt: object, _temp: float) -> str:
        called_providers.append(provider)
        return ollama_ok["content"]

    result = invoke_with_fallback(
        "질문",
        provider_mode="auto",
        groq_api_key="gsk_recorded",
        _caller=replay_caller,
        _model_checker=lambda _k, _m: False,
    )
    assert called_providers == ["ollama"]
    assert result.provider == "ollama"
    assert result.fallback_used is True
    assert result.fallback_reason is not None
