# Implementation Plan: File-Based Scanned PDF OCR Lesson

**Branch**: `019-file-ocr-pdf-lesson` | **Date**: 2026-12-07 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/019-file-ocr-pdf-lesson/spec.md)  
**Input**: Feature specification from `/specs/019-file-ocr-pdf-lesson/spec.md`

## Summary

Add a standalone file-based scanned PDF OCR lesson as **Step 48** (`48_ocr_pdf_parser_base.py`) between `47_pdf_parser_base.py` and the multi-format RAG chatbot, backed by a deterministic 2-page image-only PDF sample (`data/samples/sample_scanned.pdf`). Shift the existing multi-format RAG chatbot from Step 48 to **Step 49** (`49_multiformat_rag_chatbot.py`), explain local RapidOCR multilingual limitations alongside Vision LLM guidance (`53_vision_base.py`), and synchronize all companion Korean guides (`docs/`), `README.md`, cross-references, and offline verification tests (`tests/test_lab_outputs.py`).

## Technical Context

**Language/Version**: Python 3.12 (`uv` / `.venv`)  
**Primary Dependencies**: `pymupdf`, `rapidocr_onnxruntime` (already installed in project dependencies)  
**Storage**: Local filesystem (`data/samples/sample_scanned.pdf`)  
**Testing**: `pytest` (`uv run pytest -m "not live_llm" -v`), `tests/test_lab_outputs.py`, `tests/test_markdown_gfm.py`, `py_compile -W error`  
**Target Platform**: Linux / cross-platform local CLI (`uv run python ...`)  
**Project Type**: Curriculum repository (numbered Python lab scripts + Korean Markdown guides + pytest suite)  
**Performance Goals**: Single-command offline execution completing in a few seconds  
**Constraints**: `<= 79` chars per line in Python lab files, GFM-compliant Korean Markdown, no mocks in lab code, offline-runnable without API keys  
**Scale/Scope**: 1 new sample PDF, 1 new lab script, 1 renamed lab script, 1 new doc, 1 renamed doc, and cross-reference updates across ~7 existing files

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Target Audience & Pedagogical Clarity**: PASS — Step 48 builds incrementally on Steps 25 & 47 with plain-Korean comments explaining rasterized PDFs, OCR, and multilingual limits.
- **II. Evidence-Based Decisions**: PASS — Verified bundled `rapidocr_onnxruntime` models (`ch_PP-OCRv4`) and repo-wide Step 47/48 references before planning.
- **III. Authentic Implementation**: PASS — Uses real `pymupdf` file reading and real `RapidOCR` inference on a real image-only PDF file on disk (`data/samples/sample_scanned.pdf`).
- **IV. Pragmatic TDD**: PASS — Short procedural script verified via real offline execution in `tests/test_lab_outputs.py`; Step 49 Streamlit render and all GFM docs verified via existing test suites.
- **V. Multilingual & Pedagogical Code Standards**: PASS — English code identifiers, plain-Korean comments (`<= 79` chars), GFM-compliant Korean docs.

*Post-Phase 1 Re-Check*: All gates remain PASS with zero violations.

## Project Structure

### Documentation (this feature)

```text
specs/019-file-ocr-pdf-lesson/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
└── tasks.md             # Phase 2 output (/speckit-tasks)
```

### Source Code (repository root)

```text
data/samples/
└── sample_scanned.pdf                  # New 2-page image-only PDF sample

48_ocr_pdf_parser_base.py               # New Step 48 standalone file OCR lesson
49_multiformat_rag_chatbot.py           # Renamed from 48_multiformat_rag_chatbot.py
43_txt_md_parser_base.py                # Update 48단계 -> 49단계 comment
47_pdf_parser_base.py                   # Update next-step banner 48 -> 48 OCR
51_wine_wiki_base.py                    # Update prev-step banner -> 49단계
64_voice_rag_chatbot.py                 # Update comment 48 -> 49_multiformat_rag_chatbot.py

docs/
├── 47_PDF_문서_파싱기초.md             # Update next link -> 48_스캔_PDF_OCR_파싱기초.md
├── 48_스캔_PDF_OCR_파싱기초.md         # New Step 48 guide (with Vision LLM note)
├── 49_다중포맷_카테고리_RAG_챗봇.md    # Renamed from 48_다중포맷_카테고리_RAG_챗봇.md
└── 51_영문위키_교차언어_기초.md        # Update [r1] -> 49_다중포맷_카테고리_RAG_챗봇.md

README.md                               # Add Step 48, shift Step 48 -> Step 49
tests/test_lab_outputs.py               # Add Step 48 CLI check, update Step 49 Streamlit check
```

**Structure Decision**: Flat numbered script layout at repository root with paired guides in `docs/` and fixtures in `data/samples/`, matching all existing Chapter 1–6 lessons.

## Complexity Tracking

No constitution violations or justified deviations.
