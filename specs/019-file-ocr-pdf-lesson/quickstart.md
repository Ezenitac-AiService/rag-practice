# Quickstart Validation Guide: `019-file-ocr-pdf-lesson`

## Prerequisites
- Virtual environment synced (`uv` / `.venv`) with `pymupdf` and `rapidocr_onnxruntime` installed.
- Sample file present at `data/samples/sample_scanned.pdf`.

## Validation Steps

1. **Syntax & Style Check (<= 79 chars)**:
   - Run `uv run python -m py_compile -W error 48_ocr_pdf_parser_base.py 49_multiformat_rag_chatbot.py`
   - Verify no lines exceed `79` characters in modified/added `.py` files.

2. **Direct CLI Execution (Step 48)**:
   - Run `uv run python 48_ocr_pdf_parser_base.py`
   - Expected:
     - Exits with code `0` offline.
     - Displays `47단계` → `48단계` → `49단계` banner.
     - Reports `0자` for plain `get_text()` extraction on each page.
     - Prints OCR-recognized text lines from both pages of `data/samples/sample_scanned.pdf`.
     - Displays concise Korean guidance on multilingual OCR limits and Vision LLM (`53단계`).

3. **Full Offline Test Suite**:
   - Run `uv run pytest -m "not live_llm" -v`
   - Expected:
     - `tests/test_lab_outputs.py` passes for both `48_ocr_pdf_parser_base.py` (CLI) and `49_multiformat_rag_chatbot.py` (Streamlit render).
     - `tests/test_markdown_gfm.py` passes with `0` GFM errors across `README.md` and `docs/*.md`.
     - All offline tests pass with `0` failures.
