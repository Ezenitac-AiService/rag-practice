"""
Lesson 1: Environment Setup & Baseline LLM ("Why Do We Need RAG?").
"""

import os
import dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

# ====================================================================
# [11단계] 환경 설정 확인 및 LLM(거대 언어 모델) 단독 호출 체험
# - 이 파일에서는 2-way LLM 연결(Groq 클라우드 우선 -> Ollama 로컬
#   폴백)의
# 동작 원리를 직접 눈으로 확인할 수 있도록 코드 내부에 그대로
# 작성했습니다.
#
# [최초 1회 패키지 설치 방법 (uv)]
# - 새 폴더에서 처음 시작할 때:
#     uv init --python 3.12
# uv add python-dotenv langchain-groq langchain-ollama
# langchain-community langchain-huggingface langchain-chroma
# sentence-transformers faiss-cpu pymupdf pandas openpyxl streamlit
# python-pptx beautifulsoup4 requests pillow supertonic
# - 이미 pyproject.toml이 있는 저장소를 클론했을 때:
#     uv sync
# ====================================================================
print("=" * 60)
print("[이전 단계] 파이썬 기초 문법과 uv 가상환경 준비 완료")
print(
    "[이번 단계] 11단계: 개발 환경 점검 및 LLM 단독 질문 체험 (왜 "
    "RAG가 필요한가?)"
)
print(
    "[다음 단계] 12단계: 긴 문서를 적절한 크기로 나누는 "
    "'청킹(Chunking)'"
)
print("=" * 60)

# 1. .env 파일에서 환경 변수 불러오기
# (.env 파일에는 API 키처럼 코드에 직접 적으면 안 되는 비밀번호성
# 설정을 보관합니다.)
dotenv.load_dotenv(".env")
groq_api_key = os.getenv("GROQ_API_KEY", "").strip()
groq_model = (
    (os.getenv("GROQ_MODEL")
    or "").strip() or "openai/gpt-oss-120b"
)
provider_mode = (
    (os.getenv("LLM_PROVIDER")
    or "").strip().lower() or "auto"
)
ollama_model = (
    os.getenv("OLLAMA_MODEL", "gemma4:e4b").strip()
    or "gemma4:e4b"
)

print("\n1) 로컬 개발 환경 점검")
print(f"   - LLM_PROVIDER 설정값: {provider_mode}")
print(
    "   - GROQ_API_KEY 설정 여부: "
    + ("설정됨" if groq_api_key else "미설정 (로컬 Ollama 폴백 가능)")
)
print(f"   - 클라우드 Groq 기본 모델: {groq_model}")
print(f"   - 로컬 Ollama 기본 모델: {ollama_model}")

# 2. RAG가 없는 일반 LLM에게 우리만의 내부/최신 질문 던져보기
# - LLM(Large Language Model, 대량의 텍스트를 미리 학습한 인공지능)은
# 학습할 때 보지 못한 우리 회사 내부 문서나 최신 규정 내용은 알지
# 못합니다.
sample_question = (
    "우리 훈련 과정의 '전자정부웹사이트 UI/UX 가이드라인' PDF 3장에 "
    "나온 "
    "핵심 원칙 한 가지만 정확히 알려줘."
)
print(
    f"\n2) RAG 없이 LLM에게 직접 질문해 보기:\n   질문: "
    f"{sample_question}"
)


def check_rate_limit_error(exc: Exception) -> bool:
    """
    Check whether an exception corresponds to an HTTP 429 rate-limit
    response.
    """
    status_code = getattr(exc, "status_code", None)
    message = str(exc).lower()
    return (
        status_code == 429
        or "429" in message
        or "rate_limit" in message
        or "rate limit" in message
    )


# 3. 2-way LLM 호출 (Groq 우선 사용 -> 한도 초과(429) 또는 키 미설정
# 시 Ollama 폴백)
# - Groq 무료 등급은 분당/일일 요청 수(RPM/RPD)와 토큰 수(TPM/TPD)
#   제한이 있습니다.
# - 제한에 걸리거나 키가 없어도 수업이 끊기지 않도록 로컬 Ollama로
#   자동 전환합니다.
if provider_mode not in {"auto", "groq", "ollama"}:
    print(
        f"\n[설정 오류] 지원하지 않는 LLM_PROVIDER 값입니다: "
        f"'{provider_mode}'"
    )
    print(
        "   -> .env 파일에서 'auto', 'groq', 'ollama' 중 하나를 "
        "선택해 주세요."
    )
    raise SystemExit(1)

if provider_mode == "groq":
    candidate_providers = ["groq"]
elif provider_mode == "ollama":
    candidate_providers = ["ollama"]
else:
    candidate_providers = (
        ["groq", "ollama"] if groq_api_key else ["ollama"]
    )

response_text = None
used_provider = None

for provider in candidate_providers:
    try:
        if provider == "groq":
            if not groq_api_key:
                raise ValueError(
                    "GROQ_API_KEY가 설정되어 있지 않습니다."
                )
            print(
                f"\n   -> 클라우드 Groq API({groq_model})로 응답 "
                f"요청 중..."
            )
            llm = ChatGroq(
                model=groq_model,
                groq_api_key=groq_api_key,
                temperature=0,
            )
        else:
            print(
                f"\n   -> 로컬 Ollama({ollama_model})로 응답 요청 "
                f"중..."
            )
            llm = ChatOllama(model=ollama_model, temperature=0)

        ai_message = llm.invoke(sample_question)
        response_text = ai_message.content
        used_provider = provider
        break
    except Exception as exc:
        if provider == "groq" and provider_mode == "auto":
            reason = (
                "Groq 무료 한도(429) 초과"
                if check_rate_limit_error(exc)
                else f"Groq 연결 실패 ({type(exc).__name__})"
            )
            print(
                f"   [안내] {reason} -> 로컬 "
                f"Ollama({ollama_model})로 자동 전환합니다."
            )
        else:
            print(f"   [안내] {provider} 호출 실패: {exc}")

print("\n3) 실행 결과")
if response_text is not None:
    print(f"   - 응답 제공자: {used_provider}")
    print(f"   - AI 답변:\n{response_text}")
    print(
        "\n[핵심 깨달음] 일반 LLM은 우리가 가진 PDF 문서를 읽은 적이 "
        "없어 추측하거나 모른다고 답합니다."
    )
    print(
        "   -> 그래서 문서를 찾아서 함께 전달해 주는 'RAG(검색 증강 "
        "생성)'가 필요합니다!"
    )
else:
    print(
        "   - 로컬 환경 점검은 정상 완료되었지만, 현재 사용 가능한 "
        "LLM 제공자가 없습니다."
    )
    print(
        "   - 해결 방법 1 (클라우드): .env 파일에 "
        "GROQ_API_KEY=발급받은키 를 입력하세요."
    )
    print(
        f"   - 해결 방법 2 (로컬): Ollama 설치 후 'ollama pull "
        f"{ollama_model}' 명령을 실행하세요."
    )
    print(
        "   - 참고: 12~54단계(청킹·임베딩·유사도·벡터DB)는 LLM "
        "없이도 로컬에서 바로 실행됩니다!"
    )
