# Quickstart Validation Guide: `021-step25-ocr-improvements`

## Validation Steps

1. **Direct CLI Execution (`25_ocr_pdf_base.py`)**:
   - Run `uv run python 25_ocr_pdf_base.py`
   - Expected:
     - Exits `0`, writes `outputs/scanned_sample.pdf`, and does NOT create `scanned_sample.pdf` in repo root.
     - Prints `0)` saved file path/size, `1)` `0자`, `2)` RapidOCR text & `신뢰도(score)`, `3)` `원본 텍스트 완전 일치 여부: True`.

2. **Syntax & Style Check**:
   - Run `uv run python -W error -m py_compile 25_ocr_pdf_base.py tests/test_lab_outputs.py`
   - Verify `<= 79` chars per line in `25_ocr_pdf_base.py`.

3. **Offline Test Suite**:
   - Run `uv run pytest tests/test_lab_outputs.py -k "test_step_25" -v` and `uv run pytest tests/test_markdown_gfm.py -v`, followed by full `uv run pytest -m "not live_llm" -v`.
