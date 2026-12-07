# Data Model: File-Based Scanned PDF OCR Lesson

## Entities

### 1. Sample Scanned PDF (`data/samples/sample_scanned.pdf`)
- **Format**: Binary PDF (`2` pages), rasterized at `150` DPI and embedded as page images with no selectable text layer (`page.get_text().strip() == ""`).
- **Content**: Multi-line English/alphanumeric text across 2 pages so learners observe multi-page file iteration and reliable offline OCR extraction.
- **Constraints**: Committed to `data/samples/` for deterministic, offline execution.

### 2. Step 48 Lesson Script (`48_ocr_pdf_parser_base.py`)
- **Inputs**: `Path("data/samples/sample_scanned.pdf")`.
- **Flow**:
  1. Print `[이전 단계] 47단계`, `[이번 단계] 48단계`, `[다음 단계] 49단계` banner.
  2. Validate file existence/readability; print clear Korean guidance and exit cleanly if missing/unreadable.
  3. Open PDF with `with pymupdf.open(pdf_path) as doc:`, instantiate `RapidOCR()` once, iterate pages:
     - Check `page.get_text().strip()` (`0` chars expected).
     - Render page to PNG bytes (`page.get_pixmap(dpi=150).tobytes("png")`).
     - Extract OCR text lines (`[item[1] for item in (ocr_result or [])]`), handling empty `ocr_result` gracefully (`0` lines).
  4. Print per-page summary, total extracted lines, and a concise Korean note on local OCR multilingual limits + Vision LLM alternative (`53_vision_base.py`).
- **Constraints**: Line length `<= 79` characters; English identifiers; beginner-friendly Korean comments.

### 3. Companion Korean Guides & Curriculum Index
- `docs/48_스캔_PDF_OCR_파싱기초.md`: New guide with Mermaid diagram, CLI run command, RapidOCR multilingual limitation explanation, and Vision LLM (`53_vision_base.py`) guidance.
- `docs/49_다중포맷_카테고리_RAG_챗봇.md`: Renamed and updated from `docs/48_다중포맷_카테고리_RAG_챗봇.md`.
- `docs/47_PDF_문서_파싱기초.md`, `docs/51_영문위키_교차언어_기초.md`, `README.md`: Updated links/step numbers `47 → 48 → 49`.
