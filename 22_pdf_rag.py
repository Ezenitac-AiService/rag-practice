"""
Lesson 7: Interactive Baseline PDF Document Q&A RAG (Capstone 2).
"""

import os
import dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter as RCTS

from rag_helpers.llm_provider import invoke_with_fallback
# from rag_helpers.rag_utils import (
#     build_rag_prompt_template,
#     filter_non_empty_chunks,
#     format_docs_for_context,
#     validate_file_exists,
# )

from rag_helpers import rag_utils as ru

# ====================================================================
# [22단계] 기본 PDF 문서 대화형 Q&A RAG 시스템 (캡스톤 2)
# - 12단계의 PDF 청킹(PyMuPDFLoader +
#   RecursiveCharacterTextSplitter)과
# Chroma 벡터 DB 영속 저장, 공용 2-way LLM 모듈을 결합해 실전 PDF
# 챗봇을 만듭니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 21단계: 정형(표) 데이터로 첫 번째 RAG 파이프라인을 "
    "완성했음"
)
print(
    "[이번 단계] 22단계: 실제 PDF 문서를 Chroma DB에 저장하고 대화형 "
    "Q&A 구현하기"
)
print(
    "[다음 단계] 23단계: 최신 마크다운 구조 파싱(pymupdf4llm)으로 "
    "검색 품질 업그레이드하기"
)
print("=" * 60)

# 1. 환경 변수(.env)에서 API 키와 모델 설정 불러오기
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

PDF_FILE_PATH = "전자정부웹사이트UIUX가이드라인.pdf"
CHROMA_DB_DIR = "./chroma_db"

# 2. PDF 원본 파일 존재 여부 확인
try:
    ru.validate_file_exists(PDF_FILE_PATH)
except FileNotFoundError as exc:
    print(f"\n[오류] {exc}")
    raise SystemExit(1)

# 3. 임베딩 모델(BAAI/bge-m3) 준비
print("\n1) 임베딩 모델(BAAI/bge-m3) 로드 중...")
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True},
)

# 4. Chroma 벡터 DB 로드 또는 신규 생성
# - Chroma는 폴더에 데이터를 자동으로 영구 저장(Persist)해 두기
#   때문에,
# 두 번째 실행부터는 PDF를 다시 임베딩하지 않고 곧바로 연결할 수
# 있습니다.
if os.path.exists(CHROMA_DB_DIR) and os.listdir(CHROMA_DB_DIR):
    print(f"2) 기존 Chroma 지식 창고 연결: {CHROMA_DB_DIR}")
    vectorstore = Chroma(
        collection_name="egov_uiux_baseline",
        embedding_function=embeddings,
        persist_directory=CHROMA_DB_DIR,
    )
else:
    print(f"2) 새 Chroma 지식 창고 생성 중: {PDF_FILE_PATH}")
    # PyMuPDFLoader로 PDF 페이지를 읽고,
    # RecursiveCharacterTextSplitter로 약 700자씩 나눕니다.
    loader = PyMuPDFLoader(PDF_FILE_PATH)
    raw_docs = loader.load()
    splitter = RCTS(
        chunk_size=700,
        chunk_overlap=50,
    )
    splits = ru.filter_non_empty_chunks(
        splitter.split_documents(raw_docs)
    )
    if not splits:
        print("[오류] PDF에서 추출된 유효한 텍스트 청크가 없습니다.")
        raise SystemExit(1)

    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=embeddings,
        collection_name="egov_uiux_baseline",
        persist_directory=CHROMA_DB_DIR,
    )
    print(
        f"   -> 총 {len(splits)}개 청크 저장 완료 ({CHROMA_DB_DIR})"
    )

# 5. 검색기(Retriever: 질문과 가장 비슷한 상위 4개 청크 추출)와
# 프롬프트 템플릿 생성
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
prompt_template = ru.build_rag_prompt_template(
    "다음 전자정부 UI/UX 가이드라인 문맥"
)


def answer_pdf_question(question: str) -> None:
    """Retrieve relevant PDF chunks and print a grounded answer."""
    # 검색된 문서 조각들을 문맥 문자열로 합쳐 프롬프트에 넣습니다.
    docs = retriever.invoke(question)
    context_text = ru.format_docs_for_context(docs)
    prompt_messages = prompt_template.format_messages(
        context=context_text,
        question=question,
    )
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
        print(f"[AI 답변 ({result.provider})]\n{result.content}")
        # 검색된 청크의 페이지 메타데이터(0부터 시작하므로 +1)를 중복 없이 모아 참고 출처를 표시합니다.
        # 단, 문서에 정보가 없어 거절("모른다")한 경우에는 오해를 막기 위해 출처를 생략합니다.
        if "모른다" not in result.content:
            pages = sorted({
                int(doc.metadata["page"]) + 1
                for doc in docs
                if "page" in doc.metadata
            })
            if pages:
                page_labels = ", ".join(f"{p}페이지" for p in pages)
                print(f"[참고 출처] {PDF_FILE_PATH} ({page_labels})")
    except RuntimeError as exc:
        print(f"[안내] {exc}")


# 6. 범위 밖(Out-of-Scope) 질문 사전 검증
# - 가이드라인 PDF와 무관한 질문에는 지어내지 않고 "모른다"고 답하는지
#   먼저 확인합니다.
print("\n3) 범위 밖 질문 거절 동작 확인")
out_of_scope_query = "2026년 프로야구 한국시리즈 우승팀은 어디인가요?"
print(f"   테스트 질문: {out_of_scope_query}")
answer_pdf_question(out_of_scope_query)

# 7. 대화형 PDF Q&A 루프 ('q' 입력 시 종료)
print("\n" + "=" * 50)
print("PDF Q&A 시스템이 준비되었습니다. (종료하려면 'q' 입력)")
print("=" * 50)

while True:
    try:
        user_query = input("\n질문 입력: ").strip()
    except EOFError:
        # 파이프 입력이나 파일 끝(EOF, End Of File) 신호를 만나면 오류
        # 없이 안전하게 종료합니다.
        break
    if user_query.lower() == "q":
        print("PDF Q&A를 종료합니다.")
        break
    if not user_query:
        # 아무 글자도 입력하지 않고 엔터만 누른 경우 다시 입력을
        # 받습니다.
        continue
    answer_pdf_question(user_query)
