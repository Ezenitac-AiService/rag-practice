# Implementation Plan: Step 25 Scanned PDF Generation & OCR Verification Enhancements

**Branch**: `021-step25-ocr-improvements` | **Date**: 2026-12-07 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/021-step25-ocr-improvements/spec.md)  
**Input**: Feature specification from `/specs/021-step25-ocr-improvements/spec.md`

## Summary

Adopt the context-managed A4 scanned-PDF generation and structural/OCR/confidence/exact-match verification improvements in `25_ocr_pdf_base.py`, redirect its generated PDF path from the repository root to `outputs/scanned_sample.pdf` (auto-creating `outputs/`), remove the untracked root `scanned_sample.pdf`, and synchronize `docs/25_OCR_스캔문서_텍스트추출.md` and `tests/test_lab_outputs.py`.

## Technical Context

**Language/Version**: Python 3.12 (`uv` / `.venv`)  
**Primary Dependencies**: `pymupdf`, `rapidocr_onnxruntime`  
**Storage**: Git-ignored local output (`outputs/scanned_sample.pdf`)  
**Testing**: `pytest` (`tests/test_lab_outputs.py`, `tests/test_markdown_gfm.py`, full offline suite)  
**Target Platform**: Local Python CLI  
**Project Type**: Curriculum lab script + Korean guide + pytest suite  
**Performance Goals**: Single-command offline execution in a few seconds  
**Constraints**: `<= 79` chars per line in `25_ocr_pdf_base.py`, GFM-compliant Markdown, zero untracked root files after execution  
**Scale/Scope**: 3 tracked files (`25_ocr_pdf_base.py`, `docs/25_OCR_스캔문서_텍스트추출.md`, `tests/test_lab_outputs.py`) + removal of untracked `scanned_sample.pdf`

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — Step 25 clearly teaches image-object verification, confidence scores, and exact-match checking in plain Korean.
- **II. Evidence-Based Decisions**: PASS — Directly verified `25_ocr_pdf_base.py` runtime output, `.gitignore`, and `<= 79` char compliance.
- **III. Authentic Implementation**: PASS — Real PyMuPDF PDF generation/inspection and real RapidOCR inference.
- **IV. Pragmatic TDD**: PASS — Short procedural script verified via `tests/test_lab_outputs.py::test_step_25_ocr_pdf_base_extracts_scanned_text`.
- **V. Multilingual & Pedagogical Code Standards**: PASS — English identifiers, Korean comments, `<= 79` chars, GFM-compliant docs.

## Project Structure

### Documentation (this feature)

```text
specs/021-step25-ocr-improvements/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── tasks.md
```

### Source Code (repository root)

```text
25_ocr_pdf_base.py                      # Write to outputs/scanned_sample.pdf + keep <= 79 chars
docs/25_OCR_스캔문서_텍스트추출.md      # Sync outputs/ save, image check, score, exact match
tests/test_lab_outputs.py               # Assert outputs/scanned_sample.pdf, score, exact match
```

## Complexity Tracking

No constitution violations or justified deviations.
