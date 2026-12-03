# Implementation Plan: Step 23 Table-Page & Metadata Comparison Output

**Branch**: `010-modern-pdf-table-comparison` | **Date**: 2026-12-03 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/spec.md)  
**Input**: Feature specification from `/specs/010-modern-pdf-table-comparison/spec.md`

## Summary

Upgrade Lesson 23 (`23_modern_pdf_rag.py`) and reusable helpers in `rag_helpers/rag_utils.py` so that: (1) `doc.to_markdown(page_chunks=True, use_ocr=False)` eliminates the `RapidOCR is missing` warning on learner Windows 10/Ubuntu PCs, (2) direct `pymupdf` page loading eliminates the `langchain-community` `DeprecationWarning` in `23_modern_pdf_rag.py`, (3) sample metadata selection skips unheaded cover chunks (`{}`) to show actual `h1`/`h2`/`h3` metadata, (4) the comparison automatically locates a table-containing PDF page and prints bounded (`<= 10` lines / `<= 400` chars) side-by-side excerpts of Lesson 22 plain text vs Lesson 23 Markdown table structure, and (5) `docs/23_현대적_마크다운_PDF_RAG.md` reflects the updated comparison output while preserving its Mermaid diagram and GFM compliance.

## Technical Context

**Language/Version**: Python 3.12 (`uv` environment)  
**Primary Dependencies**: `pymupdf>=2.2` (`to_markdown(page_chunks=True, use_ocr=False)`), `langchain-core` (`Document`), `langchain-text-splitters`, `langchain-chroma`, `langchain-huggingface`  
**Storage**: Existing `./chroma_db_modern` (unchanged schema/collection `egov_uiux_modern`)  
**Testing**: `uv run pytest tests/test_rag_utils.py tests/test_markdown_gfm.py -v` and full `uv run pytest -v`  
**Target Platform**: Windows 10 (trainee lab PCs) and Ubuntu Linux  
**Project Type**: Educational RAG curriculum script + shared helper library  
**Performance Goals**: Single `page_chunks=True` pass (`< 15s` on CPU for 42-page PDF); unit tests run in `< 1s`  
**Constraints**: Must comply with Constitution `v1.2.0` (TDD-first for `rag_utils.py` helpers, no mocks/hardcoded page numbers, beginner-friendly Korean comments/output, `Markdown GFM Gate`)  
**Scale/Scope**: 4 files modified (`rag_helpers/rag_utils.py`, `tests/test_rag_utils.py`, `23_modern_pdf_rag.py`, `docs/23_현대적_마크다운_PDF_RAG.md`)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Target Audience & Pedagogical Clarity**: PASS — Non-CS trainees see real heading metadata and a concrete table-page contrast instead of `{}` and opaque counts, without confusing OCR/deprecation warnings.
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — `use_ocr=False`, `page_chunks=True`, and warning-free `pymupdf` loading were verified against PyMuPDF docs and executed directly on `전자정부웹사이트UIUX가이드라인.pdf` in [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/research.md).
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — Dynamic table-page and metadata detection works on real PDFs and real local fixtures without hardcoded page numbers or mocks.
- **IV. Pragmatic Test-Driven Development (TDD)**: PASS — New helper functions in `rag_helpers/rag_utils.py` will have failing tests written in `tests/test_rag_utils.py` first (Red) before implementation (Green), followed by end-to-end execution of `23_modern_pdf_rag.py`.
- **V. Multilingual & Pedagogical Code Standards + Markdown GFM Gate**: PASS — English identifiers with beginner-friendly Korean comments; `docs/23_현대적_마크다운_PDF_RAG.md` verified by `tests/test_markdown_gfm.py`.

*Post-Phase 1 Re-Check*: All gates remain PASS.

## Project Structure

### Documentation (this feature)

```text
specs/010-modern-pdf-table-comparison/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/
    └── comparison-output-contract.md
```

### Source Code (repository root)

```text
rag_helpers/
└── rag_utils.py                         # + select_sample_metadata_chunk, find_first_table_page_index, format_comparison_excerpt

tests/
├── test_rag_utils.py                    # + TDD unit/integration tests for comparison helpers
└── test_markdown_gfm.py                 # Existing GFM + Mermaid gate

23_modern_pdf_rag.py                     # Warning-free loading, use_ocr=False, non-empty metadata + same-page table comparison
docs/
└── 23_현대적_마크다운_PDF_RAG.md        # Updated practice verification table matching new comparison output
```

**Structure Decision**: Place reusable selection/formatting logic in `rag_helpers/rag_utils.py` for clean TDD unit testing, keep `23_modern_pdf_rag.py` concise and readable for learners, and leave `22_pdf_rag.py` untouched per clarification.

## Complexity Tracking

No Constitution violations or extra architectural complexity introduced.
