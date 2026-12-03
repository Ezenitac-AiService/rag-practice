# Contract: Step 25 OCR & Stage 4x Per-Extension CLI Steps

## 1. `25_ocr_pdf_base.py`
- **Stage Marker**: `25단계` (`[이전 단계] 24단계` → `[이번 단계] 25단계` → `[다음 단계] 31단계`)
- **Behavior**: Renders a sample image/PDF page containing text (e.g., creating a clean synthetic scanned-style PDF/image in memory or reading a fixture via `pymupdf` `get_pixmap`), shows that `get_text()` on an image-only page is empty (`0` chars), and runs `RapidOCR` to extract recognizable text.

## 2. Stage 4x CLI Scripts (`43`–`47`)
- `43_txt_md_parser_base.py` → `sample.txt`, `sample.md`
- `44_html_parser_base.py` → `sample.html` (strips `<script>`/`<style>`)
- `45_pptx_parser_base.py` → `sample.pptx` (slide body + speaker notes) + `legacy_presentation.ppt` guidance
- `46_xlsx_parser_base.py` → `car_prices.xlsx` (`data_only=True`)
- `47_pdf_parser_base.py` → `전자정부웹사이트UIUX가이드라인.pdf`
