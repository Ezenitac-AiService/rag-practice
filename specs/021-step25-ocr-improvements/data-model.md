# Data Model: Step 25 Scanned PDF Generation & OCR Verification Enhancements

## Entities

### 1. Generated Scanned PDF Artifact (`outputs/scanned_sample.pdf`)
- **Path**: `Path("outputs/scanned_sample.pdf")` (`parent.mkdir(parents=True, exist_ok=True)` before write; git-ignored via `outputs/`).
- **Format**: Single-page A4 (`src_rect`) rasterized image-only PDF compressed with `garbage=3, deflate=True`.
- **Verification**:
  - `len(pdf_doc) == 1`
  - `len(page.get_images(full=True)) > 0`
  - `page.get_text().strip() == ""`

### 2. Step 25 Lesson & Guide (`25_ocr_pdf_base.py`, `docs/25_OCR_스캔문서_텍스트추출.md`)
- **Outputs**:
  - `0)` Saved path (`outputs/scanned_sample.pdf`) and byte size
  - `1)` Plain text length (`0자`)
  - `2)` RapidOCR line count, recognized text, and confidence `score`
  - `3)` Normalized exact-match boolean (`원본 텍스트 완전 일치 여부`)
- **Constraints**: `<= 79` chars per line in `25_ocr_pdf_base.py`; GFM-compliant Korean Markdown in `docs/25_OCR_스캔문서_텍스트추출.md`.
