"""Lesson 25: Local OCR Text Extraction for Scanned Image-Only PDFs."""

import pymupdf
from rapidocr_onnxruntime import RapidOCR

# ====================================================================
# [25단계] 스캔 PDF·이미지 문서 OCR 텍스트 추출 기초 (RapidOCR)
# - 24_modern_pdf_rag.py는 텍스트가 이미 들어 있는 디지털 PDF용이므로
#   use_ocr=False로 빠르게 읽었습니다.
# - 반면 스캐너로 찍은 PDF나 이미지 파일은 get_text()가 빈 문자열을
#   반환하므로, 그림 속 글자를 읽는 OCR(광학 문자 인식)이 필요합니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 24단계: 디지털 PDF 마크다운 변환·Chroma RAG를 "
    "완성했음"
)
print(
    "[이번 단계] 25단계: 글자 데이터가 없는 이미지형 PDF에서 "
    "RapidOCR로 텍스트 추출"
)
print("[다음 단계] 31단계: Streamlit 웹 채팅 UI 기초 구현하기")
print("=" * 60)


def build_scanned_pdf_bytes(sample_line: str) -> bytes:
    """Create an in-memory image-only PDF page to simulate a scan."""
    # 1) 먼저 텍스트를 그린 뒤 get_pixmap()으로 그림(래스터 이미지)으로
    #    굳혀서 일반 텍스트 추출이 불가능한 스캔 PDF를 재현합니다.
    src_doc = pymupdf.open()
    page = src_doc.new_page()
    page.insert_text((72, 100), sample_line, fontsize=22)
    pix = page.get_pixmap(dpi=150)
    src_doc.close()

    img_doc = pymupdf.open()
    img_page = img_doc.new_page(width=pix.width, height=pix.height)
    img_page.insert_image(img_page.rect, pixmap=pix)
    pdf_bytes = img_doc.tobytes()
    img_doc.close()
    return pdf_bytes


SAMPLE_TEXT = "RAG OCR Practice: Cabernet Sauvignon 2026"
scanned_bytes = build_scanned_pdf_bytes(SAMPLE_TEXT)

with pymupdf.open(stream=scanned_bytes, filetype="pdf") as pdf_doc:
    page = pdf_doc[0]
    plain_text = page.get_text().strip()
    print(f"\n1) 일반 텍스트 추출(get_text) 결과 길이: {len(plain_text)}자")

    # 2) 이미지형 PDF 페이지를 PNG 바이트로 렌더링한 뒤 RapidOCR로
    #    글자를 인식합니다(OS 별도 바이너리 설치 없이 CPU에서 실행).
    png_bytes = page.get_pixmap(dpi=150).tobytes("png")
    ocr_engine = RapidOCR()
    ocr_result, _ = ocr_engine(png_bytes)

# RapidOCR 결과의 각 항목은 [좌표상자, 인식된 문자열, 신뢰도] 형태입니다.
recognized_lines = [item[1] for item in (ocr_result or [])]
print(f"2) RapidOCR 추출 줄 수: {len(recognized_lines)}줄")
print(f"   인식된 텍스트: {' | '.join(recognized_lines)}")
