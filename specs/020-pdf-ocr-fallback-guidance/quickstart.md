# Quickstart Validation Guide: `020-pdf-ocr-fallback-guidance`

## Prerequisites
- Virtual environment synced (`uv` / `.venv`) with `pymupdf` and `rapidocr_onnxruntime`.
- Scanned PDF sample at `data/samples/sample_scanned.pdf`.

## Validation Steps

1. **TDD Red -> Green (`tests/test_document_parsers.py`)**:
   - Run `uv run pytest tests/test_document_parsers.py -v` before implementation -> new scanned/mixed PDF tests fail.
   - Implement `_parse_pdf` empty-page OCR fallback -> re-run `uv run pytest tests/test_document_parsers.py -v` -> all pass.

2. **Syntax & Style Check**:
   - Run `uv run python -W error -m py_compile rag_helpers/document_parsers.py 49_multiformat_rag_chatbot.py tests/test_document_parsers.py`
   - Verify `<= 79` chars per line in `49_multiformat_rag_chatbot.py`.

3. **Full Offline Verification**:
   - Run `uv run pytest -m "not live_llm" -v`
   - Expected: `tests/test_document_parsers.py`, `tests/test_lab_outputs.py`, and `tests/test_markdown_gfm.py` all pass with `0` failures.
