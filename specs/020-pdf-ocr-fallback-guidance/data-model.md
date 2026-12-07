# Data Model: Empty-Page PDF OCR Fallback and Vision LLM Guidance

## Entities

### 1. PDF Page Extraction Path (`rag_helpers/document_parsers.py::_parse_pdf`)
- **Input**: `raw_bytes: bytes`, `filename: str`, `chunk_size: int`, `chunk_overlap: int`.
- **Per-Page Routing**:
  - Extract `page_text = page.get_text("text")`.
  - **Digital Page** (`page_text.strip() != ""`): skip OCR, split `page_text` directly with `location=f"page {page_idx}"`.
  - **Empty/Scanned Page** (`page_text.strip() == ""`): lazily initialize `ocr_engine = RapidOCR()` once if `None`, render `page.get_pixmap(dpi=150).tobytes("png")`, extract `[item[1] for item in (ocr_result or [])]`, join with `"\n"`.
- **Blank-Document Handling**: If all pages yield empty text after direct extraction and OCR, `filter_non_empty_chunks` returns `[]` and `parse_uploaded_bytes` returns its existing Korean empty-document `error_message`.

### 2. Pedagogical Fallback Annotation
- **Code Comments (`rag_helpers/document_parsers.py`, `49_multiformat_rag_chatbot.py`)**:
  - Plain-Korean comments at the empty-page OCR fallback block explaining why empty text implies an image page, how OCR fallback works, and noting **(comment-only, no Vision LLM code)** that Vision LLM (Step 53) is the recommended future upgrade for Korean/multilingual scans and image-based tables/diagrams.
- **UI & Study Guide (`49_multiformat_rag_chatbot.py`, `docs/49_다중포맷_카테고리_RAG_챗봇.md`)**:
  - Concise explanation of empty-page OCR fallback (from Step 48) and forward reference to Vision LLM (Step 53).
