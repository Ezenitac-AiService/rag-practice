# Research: Empty-Page PDF OCR Fallback and Vision LLM Guidance (`020-pdf-ocr-fallback-guidance`)

## 1. Empty-Page OCR Fallback in `rag_helpers/document_parsers.py`

- **Decision**: In `_parse_pdf()`, check `if not page_text.strip():` after `page.get_text("text")`, lazily instantiate `RapidOCR()` once per `_parse_pdf` call, render the page at `150` DPI to PNG bytes, and join recognized lines (`[item[1] for item in (ocr_result or [])]`) as `page_text`.
- **Rationale**:
  - Matches `48_ocr_pdf_parser_base.py` and `25_ocr_pdf_base.py` using already-installed `pymupdf` and `rapidocr_onnxruntime`.
  - Lazy initialization ensures normal digital PDFs (`sample.pdf`, `전자정부웹사이트UIUX가이드라인.pdf`) incur `0` OCR startup or inference overhead.
  - Blank white image-only pages return `ocr_result = []`/`None` -> `page_text = ""`, which `filter_non_empty_chunks` skips cleanly so `parse_uploaded_bytes` returns its existing Korean empty-content `error_message` when all pages are blank.
- **Alternatives Considered**:
  - Eagerly instantiating `RapidOCR()` at module import or start of `_parse_pdf()`: rejected to avoid unnecessary ONNX model loading on digital PDFs.
  - Adding Vision LLM fallback inside `_parse_pdf()`: explicitly rejected per user requirement (`FR-005`) because Vision LLM is not taught until Chapter 5 (`53_vision_base.py`).

## 2. Verification Strategy (Constitution Principle IV)

- **Decision**: Classify `rag_helpers/document_parsers.py` as **Modular & Multi-Step Lab Code** and follow strict TDD: add failing tests in `tests/test_document_parsers.py` using real PDF inputs (`data/samples/sample_scanned.pdf`, mixed digital+scanned PDF bytes, blank PDF bytes) first, then implement `_parse_pdf()` fallback, then update `49_multiformat_rag_chatbot.py` and `docs/49_다중포맷_카테고리_RAG_챗봇.md`, and run `tests/test_markdown_gfm.py`, `tests/test_lab_outputs.py`, and full offline `pytest`.
- **Rationale**: Real PDF fixtures verify authentic PyMuPDF + RapidOCR execution without mocks or stubs (Constitution Principle III).
