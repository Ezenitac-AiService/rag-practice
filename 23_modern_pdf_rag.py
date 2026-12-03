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
    # 텍스트 기반 PDF이므로 use_ocr=False로 불필요한 RapidOCR 설치 경고를 끕니다.
    # page_chunks=True를 사용하면 페이지별 마크다운과 전체 문서를 한 번에 얻을 수 있습니다.
    page_items = pdf_doc.to_markdown(page_chunks=True, use_ocr=False)
    page_markdowns = [item["text"] for item in page_items]
    markdown_text = "\n\n".join(
        text for text in page_markdowns if text.strip()
    )

    # 비교를 위해 22단계 방식(단순 텍스트 추출 + 글자 수 분할)도 함께 실행합니다.
    # langchain-community PyMuPDFLoader 대신 pymupdf를 직접 사용해 DeprecationWarning을 없앱니다.
    total_pages = len(pdf_doc)
    baseline_docs = [
        Document(
            page_content=page.get_text("text"),
            metadata={
                "source": PDF_FILE_PATH,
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
    sample_idx, sample_modern = ru.select_sample_metadata_chunk(modern_chunks)
    print(
        f"   - 23단계 구조 청크 수: {len(modern_chunks)}개 | 샘플 "
        f"메타데이터(청크 #{sample_idx}): {sample_modern.metadata}"
    )
    if not sample_modern.metadata:
        print("   [안내] 추출된 제목 메타데이터가 없어 기본 청크로 표시했습니다.")

    # 표(| ... |)가 포함된 동일 페이지를 찾아 두 방식의 추출 결과를 나란히 비교합니다.
    table_idx = ru.find_first_table_page_index(page_markdowns)
    if table_idx is not None:
        target_idx = table_idx
        print(f"\n   [표(테이블) 포함 {target_idx + 1}페이지 실제 추출 비교]")
    else:
        target_idx = 0
        print("\n   [참고] 표가 포함된 페이지가 없어 1페이지 기준으로 비교합니다.")

    page_md_chunks = ru.split_markdown_with_headers(
        page_markdowns[target_idx],
        chunk_size=700,
        chunk_overlap=50,
    )
    page_meta = (
        ru.select_sample_metadata_chunk(page_md_chunks)[1].metadata
        if page_md_chunks
        else sample_modern.metadata
    )
    if not page_meta:
        page_meta = sample_modern.metadata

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
