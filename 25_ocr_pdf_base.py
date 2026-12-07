"""Lesson 25: Local OCR Text Extraction for Scanned Image-Only PDFs."""

from pathlib import Path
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


def build_scanned_pdf_bytes(sample_line: str, dpi: int = 150) -> bytes:
    """Create an in-memory image-only PDF page to simulate a scan."""
    # 1) 먼저 텍스트를 그린 뒤 get_pixmap()으로 그림(래스터 이미지)으로
    #    굳혀서 일반 텍스트 추출이 불가능한 스캔 PDF를 재현합니다.
    with pymupdf.open() as src_doc:
        src_page = src_doc.new_page()  # 기본 A4 (595 x 842 pt)
        src_rect = src_page.rect
        src_page.insert_text((72, 100), sample_line, fontsize=22)
        pix = src_page.get_pixmap(dpi=dpi)

    # 2) 원본 용지 크기(src_rect)를 유지한 새 PDF 페이지에 이미지만 삽입합니다.
    with pymupdf.open() as img_doc:
        img_page = img_doc.new_page(
            width=src_rect.width,
            height=src_rect.height,
        )
        img_page.insert_image(img_page.rect, pixmap=pix)
        # garbage=3, deflate=True로 무손실 압축해 PDF 용량 증가를 방지합니다.
        return img_doc.tobytes(garbage=3, deflate=True)


SAMPLE_TEXT = "RAG OCR Practice: Cabernet Sauvignon 2026"
OUTPUT_PDF_PATH = Path("outputs/scanned_sample.pdf")
OUTPUT_PDF_PATH.parent.mkdir(parents=True, exist_ok=True)

# 1) 스캔형(이미지 전용) PDF 생성 및 파일로 저장
scanned_bytes = build_scanned_pdf_bytes(SAMPLE_TEXT)
OUTPUT_PDF_PATH.write_bytes(scanned_bytes)
print(f"\n0) PDF 파일 저장 완료: {OUTPUT_PDF_PATH.resolve()}")
print(f"   저장된 파일 크기: {OUTPUT_PDF_PATH.stat().st_size:,} bytes")

# 2) 저장된 PDF 파일을 디스크에서 다시 열어 구조 및 OCR 검증
with pymupdf.open(OUTPUT_PDF_PATH) as pdf_doc:
    assert len(pdf_doc) == 1, f"예상 페이지 수(1)와 다름: {len(pdf_doc)}"
    page = pdf_doc[0]

    # 검증 A: 페이지에 실제 이미지 객체가 삽입되었는지 확인
    embedded_images = page.get_images(full=True)
    assert len(embedded_images) > 0, "PDF 페이지에 이미지가 포함되지 않았습니다."

    # 검증 B: 일반 텍스트 추출(get_text)이 비어 있는지(이미지 전용인지) 확인
    plain_text = page.get_text().strip()
    print(f"\n1) 일반 텍스트 추출(get_text) 결과 길이: {len(plain_text)}자")
    assert plain_text == "", f"텍스트 레이어가 존재합니다: {plain_text!r}"

    # 검증 C: 이미지형 PDF 페이지를 PNG 바이트로 렌더링한 뒤 RapidOCR로 글자 인식
    png_bytes = page.get_pixmap(dpi=150).tobytes("png")
    ocr_engine = RapidOCR()
    ocr_result, _ = ocr_engine(png_bytes)

# RapidOCR 결과의 각 항목은 [좌표상자, 인식된 문자열, 신뢰도] 형태입니다.
items = ocr_result or []
recognized_lines = [item[1] for item in items]
scores = [f"{item[2]:.4f}" for item in items]
joined_text = " ".join(recognized_lines)

print(f"2) RapidOCR 추출 줄 수: {len(recognized_lines)}줄")
print(f"   인식된 텍스트: {' | '.join(recognized_lines)}")
print(f"   신뢰도(score): {', '.join(scores)}")

assert len(recognized_lines) > 0, "RapidOCR이 텍스트를 인식하지 못했습니다."

normalized_expected = " ".join(SAMPLE_TEXT.split())
normalized_actual = " ".join(joined_text.split())
is_exact_match = normalized_expected == normalized_actual
print(f"3) 원본 텍스트 완전 일치 여부: {is_exact_match}")
if not is_exact_match:
    print(f"   - 원본: {normalized_expected!r}")
    print(f"   - 인식: {normalized_actual!r}")