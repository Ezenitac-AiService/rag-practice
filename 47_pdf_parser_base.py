"""Lesson 47: Standalone PDF (.pdf) Text Extraction Base."""

from pathlib import Path
import pymupdf

# ====================================================================
# [47단계] PDF(.pdf) 문서 텍스트 추출 기초 (No Streamlit)
# - pymupdf.open() 컨텍스트 매니저(with 문)로 PDF를 열고, 페이지별
#   텍스트를 안전하게 추출한 뒤 자동으로 파일을 닫습니다.
# ====================================================================
print("=" * 60)
print("[이전 단계] 46단계: openpyxl로 .xlsx 표 행 추출을 실습했음")
print("[이번 단계] 47단계: PyMuPDF로 .pdf 페이지 텍스트 추출 기초")
print(
    "[다음 단계] 48단계: 6종 포맷 파서를 통합한 다중 포맷 카테고리 RAG"
)
print("=" * 60)

pdf_path = Path("전자정부웹사이트UIUX가이드라인.pdf")
with pymupdf.open(pdf_path) as doc:
    first_page_text = doc[0].get_text()
    total_pages = len(doc)

preview = " ".join(first_page_text.split())[:140]
print(f"\n[{pdf_path.name} (.pdf, 총 {total_pages}쪽)] 1쪽 미리보기:")
print(f"   {preview}...")
