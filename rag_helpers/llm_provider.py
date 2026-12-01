"""2-way LLM provider helper (Groq cloud primary with Ollama gemma4:e4b fallback)."""

from dataclasses import dataclass
import base64
import io
import time
from typing import Any, Callable, Literal
from groq import Groq
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from PIL import Image, UnidentifiedImageError

DEFAULT_GROQ_VISION_MODEL = "qwen/qwen3.8-27b"
DEFAULT_OLLAMA_VISION_MODEL = "gemma4:e4b"

# Literal: 지정된 문자열 값("groq" 또는 "ollama")만 허용하도록 타입을 제한하는 표시입니다.
ProviderName = Literal["groq", "ollama"]
VALID_PROVIDER_MODES = {"auto", "groq", "ollama"}

# 캐싱(Caching): 같은 (API 키, 모델명) 조합으로 모델을 여러 번 호출할 때
# 매번 Groq 서버에 "이 모델 있나요?" 하고 다시 물어보지 않도록 결과를 메모리에 기억해 둡니다.
_GROQ_MODEL_AVAILABILITY_CACHE: dict[tuple[str, str], bool] = {}


# @dataclass(frozen=True): 데이터를 담는 클래스를 간결하게 만들고,
# frozen=True로 설정해 한 번 만든 결과 값이 실수로 수정되지 않도록 보호합니다.
@dataclass(frozen=True)
class LLMInvocationResult:
    """Result returned by invoke_with_fallback with provider metadata."""

    content: str
    provider: ProviderName
    fallback_used: bool
    fallback_reason: str | None = None


def resolve_provider_order(
    provider_mode: str | None,
    groq_api_key: str | None,
) -> list[ProviderName]:
    """Determine provider execution order based on LLM_PROVIDER and GROQ_API_KEY."""
    # 환경 변수 값이 비어 있거나 공백만 있으면 기본값 'auto'를 사용합니다.
    normalized = (provider_mode or "").strip().lower() or "auto"
    if normalized not in VALID_PROVIDER_MODES:
        raise ValueError(
            f"지원하지 않는 LLM_PROVIDER 값입니다: '{normalized}'. "
            "'auto', 'groq', 'ollama' 중 하나를 지정해 주세요."
        )

    # 사용자가 명시적으로 'groq' 또는 'ollama'를 고른 경우 해당 제공자만 순서 목록에 넣습니다.
    if normalized == "groq":
        return ["groq"]
    if normalized == "ollama":
        return ["ollama"]

    # 'auto' 모드: Groq API 키가 있으면 클라우드를 먼저 시도하고,
    # 한도 초과나 장애가 발생하면 로컬 Ollama로 자동 전환(폴백)할 수 있도록 두 제공자를 순서대로 둡니다.
    has_key = bool(groq_api_key and groq_api_key.strip())
    return ["groq", "ollama"] if has_key else ["ollama"]


def is_rate_limit_error(exc: Exception) -> bool:
    """Detect HTTP 429 / Groq free-tier rate-limit errors."""
    # HTTP 429(Too Many Requests): 짧은 시간에 요청이나 토큰을 너무 많이 보내 거절되었을 때 오는 상태 코드입니다.
    status_code = getattr(exc, "status_code", None)
    message = str(exc).lower()
    return (
        status_code == 429
        or "429" in message
        or "rate_limit" in message
        or "rate limit" in message
    )


def extract_retry_after_seconds(exc: Exception) -> float | None:
    """Extract non-negative retry-after seconds from an HTTP 429 response header."""
    # Groq 서버는 429 오류를 보낼 때 응답 헤더(headers)에 "몇 초 뒤에 다시 시도하세요(retry-after)"를 알려줍니다.
    response = getattr(exc, "response", None)
    headers = getattr(response, "headers", None)
    if not headers:
        return None

    # 헤더 이름의 대소문자가 다를 수 있으므로(.lower()) 소문자로 통일해 찾습니다.
    for key, value in headers.items():
        if str(key).lower() == "retry-after":
            try:
                seconds = float(value)
                return seconds if seconds >= 0 else None
            except (TypeError, ValueError):
                return None
    return None


def _fetch_groq_model_ids(groq_api_key: str) -> list[str]:
    """Fetch active model IDs from Groq's /openai/v1/models endpoint."""
    # Groq 공식 SDK의 client.models.list()로 현재 내 API 키에서 쓸 수 있는 모델 목록을 받아옵니다.
    client = Groq(api_key=groq_api_key.strip())
    return [model.id for model in client.models.list().data]


def check_groq_model_available(
    groq_api_key: str,
    groq_model: str,
    *,
    use_cache: bool = True,
    _model_lister: Callable[[str], list[str]] | None = None,
) -> bool:
    """Check whether groq_model is active on the given Groq API key before calling."""
    # 1. 이미 같은 (API 키, 모델명)을 확인한 적이 있다면 캐시 결과를 바로 돌려줍니다.
    cache_key = (groq_api_key.strip(), groq_model)
    if use_cache and cache_key in _GROQ_MODEL_AVAILABILITY_CACHE:
        return _GROQ_MODEL_AVAILABILITY_CACHE[cache_key]

    # 2. 캐시에 없으면 Groq 모델 목록 조회 함수를 실행해 대상 모델이 포함되는지 확인합니다.
    # (_model_lister는 테스트 시 오프라인 가짜 목록 함수로 바꿔 끼울 수 있는 주입 훅입니다.)
    lister = _model_lister or _fetch_groq_model_ids
    try:
        available = groq_model in lister(groq_api_key.strip())
    except Exception:
        # 모델 목록 조회 자체에 실패한 경우(네트워크 단절·잘못된 키 등)에는 호출 불가로 판단해 폴백을 유도합니다.
        available = False

    if use_cache:
        _GROQ_MODEL_AVAILABILITY_CACHE[cache_key] = available
    return available


def _default_llm_caller(
    provider: ProviderName,
    model_name: str,
    prompt_input: Any,
    temperature: float,
    groq_api_key: str | None = None,
) -> str:
    """Invoke real ChatGroq or ChatOllama client and return text content."""
    if provider == "groq":
        if not groq_api_key or not groq_api_key.strip():
            raise ValueError("GROQ_API_KEY가 설정되어 있지 않습니다.")
        llm = ChatGroq(
            model=model_name,
            groq_api_key=groq_api_key.strip(),
            temperature=temperature,
        )
    else:
        llm = ChatOllama(model=model_name, temperature=temperature)

    response = llm.invoke(prompt_input)
    return str(response.content)


def _call_provider(
    caller: Callable[..., str],
    provider: ProviderName,
    model_name: str,
    prompt_input: Any,
    temperature: float,
    groq_api_key: str | None,
    has_custom_caller: bool,
) -> str:
    """Invoke either the default real client or an injected test replay caller."""
    # 실제 클라이언트(_default_llm_caller)와 테스트용 재생 함수(_caller)의 인자 개수를 깔끔히 맞춥니다.
    if not has_custom_caller:
        return caller(provider, model_name, prompt_input, temperature, groq_api_key)
    return caller(provider, model_name, prompt_input, temperature)


def invoke_with_fallback(
    prompt_input: Any,
    *,
    temperature: float = 0.0,
    provider_mode: str | None = None,
    groq_api_key: str | None = None,
    groq_model: str = "openai/gpt-oss-120b",
    ollama_model: str = "gemma4:e4b",
    max_retry_wait_seconds: float = 5.0,
    _caller: Callable[..., str] | None = None,
    _model_checker: Callable[[str, str], bool] | None = None,
    _sleeper: Callable[[float], None] | None = None,
) -> LLMInvocationResult:
    """Invoke LLM using 2-way selection, pre-flight model check, and retry-after fallback."""
    # Callable[..., str]: '함수를 값처럼 전달받는다'는 타입 힌트입니다.
    # _caller, _model_checker, _sleeper는 pytest 오프라인 테스트에서 실제 네트워크/대기 없이 검증할 때만 사용합니다.
    providers = resolve_provider_order(provider_mode, groq_api_key)
    caller = _caller or _default_llm_caller
    sleeper = _sleeper or time.sleep
    has_custom_caller = _caller is not None
    fallback_reason: str | None = None
    errors: list[str] = []

    for index, provider in enumerate(providers):
        model_name = groq_model if provider == "groq" else ollama_model

        # [사전 모델 가용성 확인]
        # auto 모드에서 Groq 모델이 현재 키로 호출 불가능하다면, 헛된 요청을 보내지 않고 즉시 Ollama로 넘어갑니다.
        if provider == "groq" and index + 1 < len(providers) and groq_api_key and groq_api_key.strip():
            if _model_checker is not None:
                model_ok = _model_checker(groq_api_key, model_name)
            elif not has_custom_caller:
                model_ok = check_groq_model_available(groq_api_key, model_name)
            else:
                model_ok = True

            if not model_ok:
                fallback_reason = (
                    f"Groq 모델('{model_name}')이 현재 API 키에서 사용 불가능해 로컬 Ollama로 전환했습니다."
                )
                errors.append(f"groq: model '{model_name}' unavailable")
                continue

        try:
            content = _call_provider(
                caller, provider, model_name, prompt_input, temperature, groq_api_key, has_custom_caller
            )
            return LLMInvocationResult(
                content=content,
                provider=provider,
                fallback_used=index > 0,
                fallback_reason=fallback_reason,
            )
        except Exception as exc:
            # [429 한도 초과 시 짧은 지연 재시도]
            # retry-after 대기 시간이 임계값(기본 5초) 이하라면 잠깐 기다렸다가 1회만 다시 호출해 봅니다.
            # 대기 시간이 너무 길면(예: 30초, 일일 한도 초과 등) 기다리지 않고 곧바로 Ollama 폴백으로 넘어갑니다.
            if provider == "groq" and is_rate_limit_error(exc):
                retry_after = extract_retry_after_seconds(exc)
                if retry_after is not None and retry_after <= max_retry_wait_seconds:
                    sleeper(retry_after)
                    try:
                        content = _call_provider(
                            caller, provider, model_name, prompt_input, temperature, groq_api_key, has_custom_caller
                        )
                        return LLMInvocationResult(
                            content=content,
                            provider=provider,
                            fallback_used=index > 0,
                            fallback_reason=fallback_reason,
                        )
                    except Exception as retry_exc:
                        exc = retry_exc

            errors.append(f"{provider}: {exc}")
            if provider == "groq" and index + 1 < len(providers):
                if is_rate_limit_error(exc):
                    fallback_reason = "Groq 무료 한도(429) 초과로 로컬 Ollama로 전환했습니다."
                else:
                    fallback_reason = f"Groq 호출 실패({type(exc).__name__})로 로컬 Ollama로 전환했습니다."

    joined_errors = " | ".join(errors)
    raise RuntimeError(
        "사용 가능한 LLM 제공자가 없습니다.\n"
        "- 클라우드 사용: .env 파일에 유효한 GROQ_API_KEY를 설정하세요.\n"
        f"- 로컬 사용: Ollama 설치 후 'ollama pull {ollama_model}' 명령을 실행하세요.\n"
        f"(상세 오류: {joined_errors})"
    )


def prepare_image_data_uri(
    image_bytes: bytes,
    *,
    max_dimension: int = 1024,
) -> str:
    """Validate and resize image if larger than max_dimension, returning a JPEG base64 data URI."""
    if not image_bytes:
        raise ValueError("이미지 데이터가 비어 있습니다.")

    try:
        with Image.open(io.BytesIO(image_bytes)) as img:
            rgb_img = img.convert("RGB")
            # 너무 큰 고해상도 사진은 토큰과 메모리(2GB VRAM)를 과도하게 사용하므로 최대 변 길이를 제한합니다.
            if max(rgb_img.size) > max_dimension:
                rgb_img.thumbnail((max_dimension, max_dimension), Image.Resampling.LANCZOS)
            buffer = io.BytesIO()
            rgb_img.save(buffer, format="JPEG", quality=85)
            encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
            return f"data:image/jpeg;base64,{encoded}"
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError(f"유효한 이미지 파일이 아닙니다: {exc}") from exc


def invoke_vision_with_fallback(
    prompt_text: str,
    image_bytes: bytes,
    *,
    temperature: float = 0.0,
    groq_api_key: str | None = None,
    groq_vision_model: str = DEFAULT_GROQ_VISION_MODEL,
    ollama_vision_model: str = DEFAULT_OLLAMA_VISION_MODEL,
    provider_mode: str = "auto",
) -> LLMInvocationResult:
    """Invoke 2-way Vision (Groq primary, Ollama fallback) using LangChain HumanMessage."""
    # provider_mode 유효성을 이미지 처리 전에 먼저 검증합니다.
    resolve_provider_order(provider_mode, groq_api_key)
    data_uri = prepare_image_data_uri(image_bytes)
    vision_message = HumanMessage(
        content=[
            {"type": "text", "text": prompt_text},
            {"type": "image_url", "image_url": {"url": data_uri}},
        ]
    )
    return invoke_with_fallback(
        [vision_message],
        temperature=temperature,
        provider_mode=provider_mode,
        groq_api_key=groq_api_key,
        groq_model=groq_vision_model,
        ollama_model=ollama_vision_model,
    )
