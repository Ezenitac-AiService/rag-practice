"""Lesson 48: Standalone File-Based Scanned PDF OCR Extraction Base."""

from pathlib import Path
import sys
import pymupdf
from rapidocr_onnxruntime import RapidOCR

# ====================================================================
# [48단계] 파일 기반 스캔 PDF OCR 텍스트 추출 기초 (No Streamlit)
# - 25단계에서는 이미지형 PDF를 메모리에서만 만들어 보았고,
#   47단계에서는 텍스트가 포함된 디지털 PDF 파일을 읽었습니다.
# - 이번 단계에서는 디스크에 저장된 스캔(이미지형) PDF 파일을 직접
#   열어 일반 텍스트 추출(0자)과 RapidOCR 추출 결과를 비교합니다.
# - 참고: 기본 내장 RapidOCR 모델(ch_PP-OCRv4)은 영문·숫자 위주라
#   한국어·다국어 문서나 이미지형 표·도표는 53단계 Vision LLM이
#   훨씬 정확합니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 47단계: PyMuPDF로 디지털 .pdf 텍스트 추출을 "
    "실습했음"
)
print(
    "[이번 단계] 48단계: 디스크의 스캔 PDF 파일을 읽어 RapidOCR로 "
    "텍스트 추출"
)
print(
    "[다음 단계] 49단계: 6종 포맷 파서를 통합한 다중 포맷 카테고리 RAG"
)
print("=" * 60)

pdf_path = Path("data/samples/sample_scanned.pdf")
if not pdf_path.is_file():
    print(f"\n[안내] 스캔 PDF 샘플 파일을 찾을 수 없습니다: {pdf_path}")
    print("data/samples/sample_scanned.pdf 경로를 확인해 주세요.")
    sys.exit(1)

ocr_engine = RapidOCR()
total_lines = 0

try:
    with pymupdf.open(pdf_path) as doc:
        print(f"\n[{pdf_path.name} (총 {len(doc)}쪽)] 파일 OCR 추출 시작")
        for page_num, page in enumerate(doc, start=1):
            plain_text = page.get_text().strip()
            print(
                f"\n- {page_num}쪽 일반 추출(get_text) 길이: "
                f"{len(plain_text)}자"
            )
            # 글자 레이어가 없는 페이지를 PNG 이미지로 렌더링해 OCR 수행
            png_bytes = page.get_pixmap(dpi=150).tobytes("png")
            ocr_result, _ = ocr_engine(png_bytes)
            lines = [item[1] for item in (ocr_result or [])]
            total_lines += len(lines)
            print(f"  RapidOCR 추출 줄 수: {len(lines)}줄")
            for line in lines:
                print(f"    · {line}")
except Exception as err:
    print(f"\n[안내] PDF 파일을 여는 중 오류가 발생했습니다: {err}")
    sys.exit(1)

print(f"\n총 추출 줄 수: {total_lines}줄")
print(
    "[안내] 기본 로컬 OCR은 영문·숫자 본문에 적합하며, 한국어 스캔 문서나\n"
    "       이미지형 표·도표는 53단계(53_vision_base.py)의 Vision LLM\n"
    "       방식을 활용하는 것을 권장합니다."
)
