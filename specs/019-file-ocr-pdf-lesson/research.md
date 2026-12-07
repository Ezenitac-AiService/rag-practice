# Research: File-Based Scanned PDF OCR Lesson (`019-file-ocr-pdf-lesson`)

## 1. Local OCR Engine & Multilingual Feasibility

- **Decision**: Use `pymupdf` (page rendering to PNG bytes) + `rapidocr_onnxruntime.RapidOCR` (local CPU inference) on an English/alphanumeric 2-page scanned PDF sample (`data/samples/sample_scanned.pdf`), and explicitly explain multilingual limitations + Vision LLM alternatives (`53_vision_base.py`).
- **Rationale**:
  - Inspected `.venv` `rapidocr_onnxruntime` package: bundled ONNX models are `ch_PP-OCRv4_det_infer.onnx`, `ch_ppocr_mobile_v2.0_cls_infer.onnx`, and `ch_PP-OCRv4_rec_infer.onnx`.
  - `ch_PP-OCRv4` supports Chinese, English, and digits out of the box, with no built-in Korean Hangul dictionary/model. Supporting Korean OCR directly in RapidOCR requires downloading and configuring external Korean ONNX models and character dictionaries.
  - Meanwhile, Chapter 5 (`53_vision_base.py`, `54_wine_sommelier_vision_rag.py`) already covers multimodal Vision LLM image analysis, so guiding learners there avoids redundant steps and external model downloads while teaching realistic architectural trade-offs.
- **Alternatives Considered**:
  - Downloading third-party Korean OCR ONNX models or system binaries (`tesseract-ocr`): rejected because it breaks zero-setup offline portability.
  - Adding a separate Vision-PDF lab step: rejected by user clarification (`A` on Q1 and Q4) to keep Chapter 4 focused on standalone parser bases.

## 2. Curriculum Numbering & Cross-Reference Impact

- **Decision**: Insert the new lesson as `48_ocr_pdf_parser_base.py` and shift `48_multiformat_rag_chatbot.py` → `49_multiformat_rag_chatbot.py` (and `docs/48_다중포맷_카테고리_RAG_챗봇.md` → `docs/49_다중포맷_카테고리_RAG_챗봇.md`).
- **Rationale**:
  - Repository scan (`grep`) confirmed `49` is unused in Chapter 4 (`41`–`48`), while Chapters 5 (`51`–`54`) and 6 (`61`–`64`) remain untouched.
  - Identified exact cross-references requiring sync: `43_txt_md_parser_base.py`, `47_pdf_parser_base.py`, `51_wine_wiki_base.py` (which also had a stale `44단계` reference), `64_voice_rag_chatbot.py`, `docs/47_PDF_문서_파싱기초.md`, `docs/51_영문위키_교차언어_기초.md`, `README.md`, and `tests/test_lab_outputs.py`.
- **Alternatives Considered**:
  - Sub-numbering (`47b_*` / `47_2_*`): rejected because every lab in the repository follows `[0-9][0-9]_*.py`.

## 3. Verification Classification (Constitution Principle IV)

- **Decision**: Classify `48_ocr_pdf_parser_base.py` as a **Short Procedural Script** (concise sequential CLI lesson without custom helper modules or complex branching) verified via real offline CLI execution in `tests/test_lab_outputs.py`, and verify `49_multiformat_rag_chatbot.py` via `tests/test_lab_outputs.py` Streamlit render checks plus `tests/test_markdown_gfm.py` for all updated/new Markdown docs.
- **Rationale**: Matches `43`–`47` parser base verification in `tests/test_lab_outputs.py` without mocks or hardcoded outputs.
