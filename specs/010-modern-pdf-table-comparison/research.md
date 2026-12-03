# Research: Step 23 Table-Page & Metadata Comparison Output

**Feature**: `010-modern-pdf-table-comparison` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/spec.md)

## Research Summary

### 1. Eliminating `Warning: RapidOCR is missing` in PyMuPDF 2.x

- **Decision**: Pass `use_ocr=False` to `pdf_doc.to_markdown(page_chunks=True, use_ocr=False)`.
- **Rationale**: Verified against PyMuPDF official documentation (`pymupdf.readthedocs.io`) and empirically tested in this workspace's `pymupdf 2.2` environment on `전자정부웹사이트UIUX가이드라인.pdf` (42 pages). Calling `doc.to_markdown()` with default settings triggers `=== Document parser messages === Warning: RapidOCR is missing. Install for much improved OCR results.`, whereas `use_ocr=False` disables optional OCR probing cleanly for text-based PDFs and eliminates the warning entirely.
- **Alternatives considered**:
  - Adding `rapidocr` as a project dependency: Rejected because `전자정부웹사이트UIUX가이드라인.pdf` is a text-based PDF and installing extra ONNX/OCR binaries on trainees' Windows 10 PCs violates our lightweight CPU-friendly setup.
  - Redirecting `stdout`/`stderr`: Rejected because hiding real errors would mask genuine failures.

### 2. Eliminating `langchain-community` `DeprecationWarning`

- **Decision**: Replace `from langchain_community.document_loaders import PyMuPDFLoader` in `23_modern_pdf_rag.py` with direct `pymupdf` page-by-page extraction into `langchain_core.documents.Document` objects (`page_content=page.get_text("text")`, `metadata={"source": ..., "page": idx, "total_pages": len(pdf_doc)}`).
- **Rationale**: Verified with `uv run python -W error`: `langchain_community.document_loaders.PyMuPDFLoader` emits a `DeprecationWarning` announcing `langchain-community` sunset on import, whereas direct `pymupdf` extraction uses the already-imported `pymupdf` library with zero deprecation warnings, zero new dependencies, and identical page-level plain-text baseline chunks for comparison.
- **Alternatives considered**:
  - Adding `warnings.filterwarnings("ignore", category=DeprecationWarning)`: Rejected as masking deprecation rather than removing the deprecated import.
  - Installing `langchain-pymupdf` / another integration package: Rejected to avoid adding a new dependency for a 5-line baseline loader already backed by `pymupdf`.

### 3. Selecting Non-Empty Heading Metadata & Same-Page Table Excerpts

- **Decision**:
  1. **Sample Metadata Selection**: Pick the first chunk in `modern_chunks` whose `metadata` dictionary is non-empty (falling back to `{}` with a clear Korean note only if no chunk has heading metadata). Empirically, on `전자정부웹사이트UIUX가이드라인.pdf`, chunk `0` is the unheaded cover (`{}`), while `22` of `23` chunks have populated heading metadata starting at chunk `1` (`{'h2': '전자정부웹사이트UI·UX 가이드라인의이해'}`).
  2. **Same-Page Table Detection via `page_chunks=True`**: Call `pdf_doc.to_markdown(page_chunks=True, use_ocr=False)` once to obtain all 42 per-page Markdown dicts (`metadata['page_number']`, `text`). Detect the first page whose Markdown `text` contains a Markdown table (`|` and `|---`). Empirically, pages `33`, `38`, `39` (1-based `page_number`) contain Markdown tables.
  3. **Paired Comparison & Bounded Excerpt Helper**: Add pure, testable helper functions in `rag_helpers/rag_utils.py`:
     - `select_sample_metadata_chunk(chunks)`: returns the first chunk with non-empty metadata (or `chunks[0]` if none).
     - `find_first_table_page_index(page_markdowns)`: returns the 0-based index of the first page containing Markdown table syntax (`|` and `|---`), or `None` if absent.
     - `format_comparison_excerpt(text, *, max_lines=10, max_chars=400, focus_keyword=None)`: extracts up to `max_lines` / `max_chars` centered around the table region (e.g., `|` line) when present, appending `...` when truncated.
- **Rationale**: Separating pure selection/formatting logic into `rag_helpers/rag_utils.py` satisfies Constitution Principle IV (TDD for reusable functions) and Principle III (deterministic unit tests against real fixtures and the real PDF without mocking).
- **Alternatives considered**:
  - Hardcoding page `32` (1-based page `33`): Rejected because hardcoding breaks on other PDFs and violates `FR-002` / `FR-005`.
  - Calling `doc.to_markdown(pages=[pno])` in a 42-page loop: Rejected because re-invoking layout analysis 42 times is slower than a single `page_chunks=True` call.
