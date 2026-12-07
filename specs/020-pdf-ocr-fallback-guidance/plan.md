# Implementation Plan: Empty-Page PDF OCR Fallback and Vision LLM Guidance in Step 49

**Branch**: `020-pdf-ocr-fallback-guidance` | **Date**: 2026-12-07 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/020-pdf-ocr-fallback-guidance/spec.md)  
**Input**: Feature specification from `/specs/020-pdf-ocr-fallback-guidance/spec.md`

## Summary

Add lazy empty-page local OCR fallback (`RapidOCR`) to `_parse_pdf()` in `rag_helpers/document_parsers.py` so scanned/image-only PDF pages uploaded in Step 49 (`49_multiformat_rag_chatbot.py`) are extracted automatically while digital-text pages bypass OCR. Annotate the fallback site, Step 49 UI guidance, and `docs/49_다중포맷_카테고리_RAG_챗봇.md` with clear Korean explanations noting that Vision LLM (covered later in Step 53) is not implemented here yet and is the recommended approach for Korean/multilingual scans or image-based tables and diagrams.

## Technical Context

**Language/Version**: Python 3.12 (`uv` / `.venv`)  
**Primary Dependencies**: `pymupdf`, `rapidocr_onnxruntime` (already installed)  
**Storage**: N/A (in-memory uploaded bytes processed per parse call)  
**Testing**: `pytest` (`tests/test_document_parsers.py`, `tests/test_lab_outputs.py`, `tests/test_markdown_gfm.py`)  
**Target Platform**: Local Python / Streamlit app (`49_multiformat_rag_chatbot.py`)  
**Project Type**: Curriculum helper module + Streamlit lesson + Korean guide + pytest suite  
**Performance Goals**: Zero OCR overhead on digital PDFs; single lazy `RapidOCR()` instance per multi-page scanned PDF  
**Constraints**: No Vision LLM code in Step 49 (comment/doc guidance only); `<= 79` chars in `49_multiformat_rag_chatbot.py`; GFM-compliant Korean docs; offline-testable  
**Scale/Scope**: 4 files touched (`rag_helpers/document_parsers.py`, `49_multiformat_rag_chatbot.py`, `docs/49_다중포맷_카테고리_RAG_챗봇.md`, `tests/test_document_parsers.py`)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Target Audience & Pedagogical Clarity**: PASS — Explains empty-page OCR fallback and Vision LLM boundary in plain Korean without jumping ahead of Chapter 5.
- **II. Evidence-Based Decisions**: PASS — Inspected `rag_helpers/document_parsers.py::_parse_pdf` and `tests/test_document_parsers.py` directly before planning.
- **III. Authentic Implementation**: PASS — Uses real `pymupdf` + `RapidOCR` and real PDF fixtures in tests.
- **IV. Pragmatic TDD**: PASS — Tests written first in `tests/test_document_parsers.py` before modifying `rag_helpers/document_parsers.py`.
- **V. Multilingual & Pedagogical Code Standards**: PASS — English identifiers, Korean comments, `<= 79` chars in lab script, GFM-compliant docs.

*Post-Phase 1 Re-Check*: All gates remain PASS.

## Project Structure

### Documentation (this feature)

```text
specs/020-pdf-ocr-fallback-guidance/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
└── tasks.md             # Phase 2 output (/speckit-tasks)
```

### Source Code (repository root)

```text
rag_helpers/
└── document_parsers.py                 # Lazy empty-page RapidOCR fallback + Korean comments

49_multiformat_rag_chatbot.py           # Stage guidance + comment-only Vision LLM forward note

docs/
└── 49_다중포맷_카테고리_RAG_챗봇.md    # Empty-page OCR fallback & Step 53 Vision LLM note

tests/
└── test_document_parsers.py            # TDD tests for scanned, mixed, and blank PDFs
```

**Structure Decision**: Minimal localized update across the existing Step 49 helper, chatbot UI, Korean guide, and parser unit/integration tests.

## Complexity Tracking

No constitution violations or justified deviations.
