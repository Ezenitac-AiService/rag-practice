"""Lesson 6: Structured/Tabular Data RAG (Capstone 1)."""

import os
import dotenv
import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# 11단계에서는 파일 안에 직접 적었던 2-way LLM 연결 코드를,
# 21단계부터는 재사용하기 좋게 분리해 둔 공용 모듈(rag_helpers)에서
# 불러옵니다.
from rag_helpers.llm_provider import invoke_with_fallback
from rag_helpers.rag_utils import (
    build_rag_prompt_template,
    format_car_price_rows,
    format_docs_for_context,
    validate_file_exists,
)

# ====================================================================
# [21단계] 정형(표) 데이터 기반 RAG 완성하기 (캡스톤 1)
# - 15단계에서 만든 FAISS 벡터 DB와 11단계의 2-way LLM(공용 모듈)을
#   하나로 연결합니다.
# - 이번 단계부터는 재사용 가능한 기능을 rag_helpers 공용 모듈에서
#   불러와 코드를 깔끔하게 유지합니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 15단계: FAISS 벡터 DB에 데이터를 저장하고 관련 "
    "문서를 검색했음"
)
print(
    "[이번 단계] 21단계: 검색된 표 데이터와 2-way LLM을 결합한 RAG "
    "파이프라인 실행"
)
print(
    "[다음 단계] 22단계: 긴 PDF 문서를 대상으로 대화형 Q&A RAG "
    "시스템 만들기"
)
print("=" * 60)

# 1. .env 파일에서 API 키와 모델 설정 불러오기
dotenv.load_dotenv(".env")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
GROQ_MODEL = (
    (os.getenv("GROQ_MODEL")
    or "").strip() or "openai/gpt-oss-120b"
)
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "auto").strip()
OLLAMA_MODEL = (
    os.getenv("OLLAMA_MODEL", "gemma4:e4b").strip()
    or "gemma4:e4b"
)

EXCEL_FILE_PATH = "car_prices.xlsx"
FAISS_DB_PATH = "./faiss_car_prices"

# 2. 데이터 파일이 실제로 존재하는지 먼저 확인 (없으면 친절한 한국어
# 안내 후 종료)
try:
    validate_file_exists(EXCEL_FILE_PATH)
except FileNotFoundError as exc:
    print(f"\n[오류] {exc}")
    raise SystemExit(1)

# 3. 텍스트를 숫자 벡터로 바꿔 주는 임베딩 모델(BAAI/bge-m3) 준비
# (15단계에서 벡터 DB를 만들 때 쓴 것과 반드시 같은 임베딩 모델을 써야
# 검색이 정확합니다.)
print("\n1) 임베딩 모델(BAAI/bge-m3) 로드 중...")
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True},
)

# 4. 15단계에서 생성한 FAISS 저장소가 있으면 재사용하고, 없으면 엑셀을
# 읽어 새로 생성합니다.
if os.path.exists(FAISS_DB_PATH):
    print(
        f"2) 15단계에서 생성한 FAISS 저장소 재사용: {FAISS_DB_PATH}"
    )
    # allow_dangerous_deserialization=True: 내가 직접 만든 로컬 인덱스
    # 파일을 불러올 때만 켜는 안전 옵션입니다.
    vectorstore = FAISS.load_local(
        FAISS_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True,
    )
else:
    print(f"2) 새 FAISS 저장소 생성 중: {EXCEL_FILE_PATH}")
    df = pd.read_excel(EXCEL_FILE_PATH)
    texts = format_car_price_rows(df)
    vectorstore = FAISS.from_texts(texts, embeddings)
    vectorstore.save_local(FAISS_DB_PATH)

# 5. 검색기(Retriever) 및 프롬프트 템플릿 준비
# - as_retriever(search_kwargs={"k": 5}): 질문과 가장 비슷한 상위 5개
#   문장을 찾아오는 검색기 객체로 변환합니다.
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
prompt_template = build_rag_prompt_template("주어진 자동차 가격 정보")

# 6. 정상 질문 + 문서 범위 밖(Out-of-Scope) 질문 준비
# - 범위 밖 질문을 넣는 이유: RAG가 없는 말까지 지어내지 않고
#   "모른다"고 정확히 거절하는지 검증하기 위해서입니다.
queries = [
    "아반떼의 제조사는 어디인가요?",
    "현대에서 가장 비싼 자동차는 무엇인가요?",
    # 문서에 없는 범위 밖 질문
    "화성 탐사선 로버의 한국 출고 가격은 얼마인가요?",
]

print("\n3) 표 데이터 RAG 질의응답 실행")
for query in queries:
    print(f"\n질문: {query}")
    # (1) Retrieval(검색): 질문과 의미가 비슷한 자동차 가격 문장 5개를
    # 벡터 DB에서 찾습니다.
    retrieved_docs = retriever.invoke(query)
    # (2) Augmentation(보강): 찾은 문장들을 하나의 긴 문맥(Context)
    # 문자열로 합치고 프롬프트에 끼워 넣습니다.
    context_text = format_docs_for_context(retrieved_docs)
    prompt_messages = prompt_template.format_messages(
        context=context_text,
        question=query,
    )

    # (3) Generation(생성): temperature=0.0으로 창의성을 낮춰 사실
    # 기반의 일관된 답변을 생성합니다.
    # [참고] 엑셀 원본 표에는 4086000처럼 쉼표 없는 숫자가 들어 있지만,
    # LLM은 읽기 편하도록 4,086,000만원처럼 천 단위 쉼표를 붙여 답할 수 있습니다.
    # 표기 형식만 다를 뿐 동일한 근거 수치입니다.
    try:
        result = invoke_with_fallback(
            prompt_messages,
            temperature=0.0,
            provider_mode=LLM_PROVIDER,
            groq_api_key=GROQ_API_KEY,
            groq_model=GROQ_MODEL,
            ollama_model=OLLAMA_MODEL,
        )
        if result.fallback_used and result.fallback_reason:
            print(f"   [폴백 안내] {result.fallback_reason}")
        print(f"답변 ({result.provider}): {result.content}")
    except RuntimeError as exc:
        print(f"   [안내] {exc}")
        break
