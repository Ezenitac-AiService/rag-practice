"""
Lesson 8: Modern-Trend PDF RAG Upgrade (Structure-Aware Markdown
Parsing).
"""

import os
import dotenv
import pymupdf
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag_helpers.llm_provider import invoke_with_fallback
from rag_helpers import rag_utils as ru
# from rag_helpers.rag_utils import (
#     build_rag_prompt_template,
#     filter_non_empty_chunks,
#     format_docs_for_context,
#     split_markdown_with_headers,
#     validate_file_exists,
# )

# ====================================================================
# [23단계] 최신 트렌드 개선 - 구조 인식 마크다운 파싱(PyMuPDF 2.x) +
# 헤더 기반 청킹
# - 22단계의 PyMuPDFLoader는 제목(#)과 표(|) 구조를 단순 텍스트로
#   뭉개는 한계가 있습니다.
# - PyMuPDF 2.x의 to_markdown()으로 PDF를 마크다운으로 변환한 뒤
#   MarkdownHeaderTextSplitter로
# 나누면 제목 계층 메타데이터(h1, h2, h3)가 보존되어 검색 정확도와
# 문맥 이해가 좋아집니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 22단계: 기본 PDF 텍스트 추출(PyMuPDFLoader) 기반 "
    "RAG를 구현했음"
)
print(
    "[이번 단계] 23단계: PyMuPDF 2.x 마크다운 변환 + 헤더 기반 "
    "청킹으로 품질 업그레이드"
)
print("[다음 단계] 31단계: Streamlit 웹 채팅 UI 기초 구현하기")
print("=" * 60)

# 1. 환경 변수(.env) 불러오기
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
# 22단계(./chroma_db)와 데이터가 섞이지 않도록 23단계 전용 폴더를 따로
# 씁니다.
CHROMA_MODERN_DIR = "./chroma_db_modern"

try:
    ru.validate_file_exists(PDF_FILE_PATH)
except FileNotFoundError as exc:
    print(f"\n[오류] {exc}")
    raise SystemExit(1)

# 2. 기존 단순 텍스트 청킹(22단계) vs 최신 마크다운 구조 청킹(23단계)
# 나란히 비교
# - with 문(컨텍스트 매니저): PDF 파일을 연 뒤 작업이 끝나면 자동으로
#   안전하게 닫아 줍니다.
print(
    f"\n1) PDF 마크다운 구조 추출 중 (PyMuPDF 2.x to_markdown): "
    f"{PDF_FILE_PATH}"
)
with pymupdf.open(PDF_FILE_PATH) as pdf_doc:
    # 1) 텍스트가 이미 들어 있는 PDF이므로 OCR(이미지 글자 인식) 검사를 끕니다(use_ocr=False).
    #    이렇게 하면 훈련생 PC에 RapidOCR이 없어도 불필요한 설치 경고 문구가 뜨지 않습니다.
    # 2) page_chunks=True를 주면 전체 문자열 대신 페이지별 정보 딕셔너리 리스트를 돌려줍니다.
    #    덕분에 뒤에서 "몇 페이지에 표가 있는지" 정확히 찾아 22단계와 1:1 비교할 수 있습니다.
    page_items = pdf_doc.to_markdown(page_chunks=True, use_ocr=False)
    # 각 페이지 딕셔너리에서 마크다운 본문("text")만 뽑아 리스트로 모읍니다.
    page_markdowns = [item["text"] for item in page_items]
    # 빈 페이지는 건너뛰고(if text.strip()), 페이지 사이를 빈 줄 2개(\n\n)로 이어 전체 마크다운을 만듭니다.
    markdown_text = "\n\n".join(
        text for text in page_markdowns if text.strip()
    )

    # 비교를 위해 22단계 방식(단순 텍스트 추출 + 글자 수 분할)도 함께 실행합니다.
    # 구버전 경고(DeprecationWarning)가 뜨는 langchain-community PyMuPDFLoader 대신,
    # 이미 열어 둔 pymupdf 객체에서 페이지별 일반 텍스트(get_text("text"))를 직접 뽑아 Document로 감쌉니다.
    total_pages = len(pdf_doc)
    baseline_docs = [
        Document(
            page_content=page.get_text("text"),
            metadata={
                "source": PDF_FILE_PATH,
                # 파이썬 인덱스는 0부터 시작하므로 1페이지는 page=0으로 기록됩니다.
                "page": idx,
                "total_pages": total_pages,
            },
        )
        for idx, page in enumerate(pdf_doc)
    ]

# 마크다운 제목(#, ##, ###) 단위로 먼저 나누고, 긴 문단만 추가로 700자
# 제한 분할합니다.
modern_chunks = ru.split_markdown_with_headers(
    markdown_text,
    chunk_size=700,
    chunk_overlap=50,
)

baseline_chunks = ru.filter_non_empty_chunks(
    RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=50,
    ).split_documents(baseline_docs)
)

print("\n2) 22단계(기본 텍스트) vs 23단계(마크다운 구조) 청킹 비교")
print(
    f"   - 22단계 기본 청크 수: {len(baseline_chunks)}개 | 샘플 "
    f"메타데이터: {baseline_chunks[0].metadata}"
)
if modern_chunks:
    # 표지처럼 제목(#, ##)이 없는 첫 청크(인덱스 0)는 메타데이터가 {}로 비어 있을 수 있습니다.
    # select_sample_metadata_chunk()는 실제로 제목 메타데이터(h1/h2/h3)가 채워진 첫 청크를 찾아 줍니다.
    sample_idx, sample_modern = ru.select_sample_metadata_chunk(modern_chunks)
    print(
        f"   - 23단계 구조 청크 수: {len(modern_chunks)}개 | 샘플 "
        f"메타데이터(청크 #{sample_idx}): {sample_modern.metadata}"
    )
    if not sample_modern.metadata:
        print("   [안내] 추출된 제목 메타데이터가 없어 기본 청크로 표시했습니다.")

    # 표(| ... |)가 포함된 동일 페이지를 찾아 두 방식의 추출 차이를 나란히 비교합니다.
    # find_first_table_page_index()는 표가 있으면 0부터 시작하는
    # 페이지 번호(정수)를, 없으면 None을 반환합니다.
    table_idx = ru.find_first_table_page_index(page_markdowns)
    if table_idx is not None:
        target_idx = table_idx
        # 사람 눈으로 보는 페이지 번호는 1부터 시작하므로 출력 시 target_idx + 1을 표시합니다.
        print(f"\n   [표(테이블) 포함 {target_idx + 1}페이지 실제 추출 비교]")
    else:
        # 표가 전혀 없는 PDF라도 오류가 나지 않도록 1페이지(인덱스 0)로 안전하게 폴백합니다.
        target_idx = 0
        print("\n   [참고] 표가 포함된 페이지가 없어 1페이지 기준으로 비교합니다.")

    # 선택된 비교 대상 페이지 자체를 헤더 기준으로 나누어 해당 페이지의 제목 메타데이터를 확인합니다.
    page_md_chunks = ru.split_markdown_with_headers(
        page_markdowns[target_idx],
        chunk_size=700,
        chunk_overlap=50,
    )
    # 페이지 안에 제목이 없어 메타데이터가 비어 있으면 전체 문서에서 찾은 대표 메타데이터로 보완합니다.
    page_meta = (
        ru.select_sample_metadata_chunk(page_md_chunks)[1].metadata
        if page_md_chunks
        else sample_modern.metadata
    )
    if not page_meta:
        page_meta = sample_modern.metadata

    # 터미널 화면이 길어지지 않도록 각 방식의 본문을 최대 10줄·400자 이내로 발췌합니다.
    # 23단계는 표(|) 시작 줄부터 우선 보여 주어 행·열 구조가 살아 있음을 바로 확인할 수 있게 합니다.
    baseline_excerpt = ru.format_comparison_excerpt(
        baseline_docs[target_idx].page_content,
        max_lines=10,
        max_chars=400,
        prefer_table=False,
    )
    modern_excerpt = ru.format_comparison_excerpt(
        page_markdowns[target_idx],
        max_lines=10,
        max_chars=400,
        prefer_table=(table_idx is not None),
    )

    print(
        f"   [22단계 방식 - 일반 텍스트] 메타데이터: "
        f"{baseline_docs[target_idx].metadata}"
    )
    # 발췌 문자열을 줄 단위로 나누어(splitlines) 앞쪽에 들여쓰기를 맞춰 출력합니다.
    for line in baseline_excerpt.splitlines():
        print(f"      {line}")

    print(f"   [23단계 방식 - 마크다운 구조] 메타데이터: {page_meta}")
    for line in modern_excerpt.splitlines():
        print(f"      {line}")
else:
    print("[오류] 마크다운 추출 결과가 비어 있습니다.")
    raise SystemExit(1)

# 3. 23단계 전용 Chroma 벡터 DB(./chroma_db_modern) 저장 및 검색기
# 준비
print("\n3) 임베딩 모델(BAAI/bge-m3) 로드 및 최신 컬렉션 준비 중...")
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True},
)

if (
    os.path.exists(CHROMA_MODERN_DIR)
    and os.listdir(CHROMA_MODERN_DIR)
):
    print(f"   -> 기존 최신 Chroma 저장소 연결: {CHROMA_MODERN_DIR}")
    vectorstore = Chroma(
        collection_name="egov_uiux_modern",
        embedding_function=embeddings,
        persist_directory=CHROMA_MODERN_DIR,
    )
else:
    print(f"   -> 새 최신 Chroma 저장소 생성: {CHROMA_MODERN_DIR}")
    vectorstore = Chroma.from_documents(
        documents=modern_chunks,
        embedding=embeddings,
        collection_name="egov_uiux_modern",
        persist_directory=CHROMA_MODERN_DIR,
    )

retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
prompt_template = ru.build_rag_prompt_template(
    "다음 마크다운 구조 기반 전자정부 UI/UX 가이드라인 문맥"
)

# 4. 실제 문서 질문 + 범위 밖 질문 검증 (2-way LLM 공용 모듈 호출)
sample_queries = [
    "전자정부 웹사이트 UI/UX 가이드라인의 주요 목적이나 기본 원칙은 "
    "무엇인가요?",
    # 범위 밖 질문
    "화성 기지 건설을 위한 우주선 연료 규격은 무엇인가요?",
]

print("\n4) 최신 구조 청킹 RAG 질의응답 확인")
for query in sample_queries:
    print(f"\n질문: {query}")
    retrieved_docs = retriever.invoke(query)
    context_text = ru.format_docs_for_context(retrieved_docs)
    prompt_messages = prompt_template.format_messages(
        context=context_text,
        question=query,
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
        print(f"답변 ({result.provider}): {result.content}")
    except RuntimeError as exc:
        print(f"   [안내] {exc}")
        break
