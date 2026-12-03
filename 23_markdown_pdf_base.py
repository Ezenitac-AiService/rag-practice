"""Lesson 23: PDF-to-Markdown Conversion & Header Splitting Base."""

import pymupdf

from rag_helpers.rag_utils import (
    split_markdown_with_headers,
    validate_file_exists,
)

# ====================================================================
# [23단계] PDF 마크다운 변환 및 헤더 기반 청킹 기초 (No Chroma/LLM)
# - 22_pdf_rag.py의 PyPDFLoader는 제목(#)과 표(|)를 일반 글자로만
#   읽는 한계가 있습니다.
# - 24단계(현대적 PDF RAG)로 넘어가기 전에, PyMuPDF 2.x의
#   to_markdown()과 헤더 기반 분할만 단독으로 실행해 원리를 확인합니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 22단계: 기본 PDF 텍스트 추출(PyPDFLoader) 기반 "
    "RAG를 구현했음"
)
print(
    "[이번 단계] 23단계: PDF를 마크다운으로 변환하고 제목 헤더(#, ##)로 "
    "분할하는 기초 확인"
)
print(
    "[다음 단계] 24단계: 구조가 살아 있는 헤더 청크를 Chroma에 저장해 "
    "RAG 완성"
)
print("=" * 60)

PDF_FILE_PATH = "전자정부웹사이트UIUX가이드라인.pdf"

try:
    validate_file_exists(PDF_FILE_PATH)
except FileNotFoundError as exc:
    print(f"\n[오류] {exc}")
    raise SystemExit(1)

print(f"\n1) PDF -> 마크다운 변환 중: {PDF_FILE_PATH}")
with pymupdf.open(PDF_FILE_PATH) as pdf_doc:
    # use_ocr=False: 이미 텍스트가 들어 있는 PDF이므로 이미지 OCR
    # 검사를 꺼서 불필요한 RapidOCR 경고 없이 빠르게 변환합니다.
    page_items = pdf_doc.to_markdown(page_chunks=True, use_ocr=False)

page_markdowns = [
    item["text"] for item in page_items if item.get("text", "").strip()
]
full_markdown = "\n\n".join(page_markdowns)
print(f"   -> 변환된 유효 페이지 수: {len(page_markdowns)}페이지")

print("\n2) 마크다운 헤더(#, ##, ###) 기준 분할 실행 중...")
chunks = split_markdown_with_headers(
    full_markdown,
    chunk_size=700,
    chunk_overlap=50,
)
print(f"   -> 생성된 구조 청크 수: {len(chunks)}개")

# 제목 계층 메타데이터(h1/h2/h3)가 실제로 붙은 첫 청크를 찾아 출력합니다.
sample = next(
    (c for c in chunks if any(k in c.metadata for k in ("h1", "h2", "h3"))),
    chunks[0],
)
print(f"\n3) 샘플 청크 메타데이터: {sample.metadata}")
print(f"   본문 미리보기: {sample.page_content[:140]!r}...")
