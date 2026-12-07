---

description: "Task list for Step 25 Scanned PDF Generation & OCR Verification Enhancements (021-step25-ocr-improvements)"
---

# Tasks: Step 25 Scanned PDF Generation & OCR Verification Enhancements

**Input**: Design documents from `/specs/021-step25-ocr-improvements/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`US1`, `US2`)
- Exact file paths are included in every task description.

---

## Phase 1: Setup (Shared Prerequisites)

- [x] T001 Verify `outputs/` is listed in `.gitignore` and `25_ocr_pdf_base.py` executes cleanly

---

## Phase 2: User Story 1 - Generate, Persist, and Verify Simulated Scanned PDF in Step 25 (Priority: P1) 🎯 MVP

**Goal**: Redirect Step 25's generated scanned PDF to `outputs/scanned_sample.pdf` (auto-creating `outputs/`), preserve the improved A4 compression and structural/OCR/score/exact-match checks, and remove the untracked root `scanned_sample.pdf`.

**Independent Test**: Run `uv run python 25_ocr_pdf_base.py` and confirm exit `0`, `outputs/scanned_sample.pdf` created, `<= 79` chars per line, and no untracked `scanned_sample.pdf` at repo root.

- [x] T002 [US1] Update `OUTPUT_PDF_PATH` to `Path("outputs/scanned_sample.pdf")` with `parent.mkdir(parents=True, exist_ok=True)` per `data-model.md` (`Generated Scanned PDF Artifact.Path`, `Step 25 Lesson & Guide.Constraints`) in `25_ocr_pdf_base.py`
- [x] T003 [US1] Remove untracked `scanned_sample.pdf` from repository root and verify `uv run python 25_ocr_pdf_base.py` leaves `git status` clean of root PDFs

---

## Phase 3: User Story 2 - Synchronize Step 25 Korean Guide & Automated Checks (Priority: P2)

**Goal**: Align `docs/25_OCR_스캔문서_텍스트추출.md` and `tests/test_lab_outputs.py` with the updated `outputs/scanned_sample.pdf` path, image-object verification, confidence score, and exact-match reporting.

**Independent Test**: Run `uv run pytest tests/test_lab_outputs.py -k "test_step_25" -v` and `uv run pytest tests/test_markdown_gfm.py -v`.

- [x] T004 [P] [US2] Update Step 25 Korean guide to describe `outputs/scanned_sample.pdf`, image-object check, confidence score, and exact-match check per `data-model.md` (`Step 25 Lesson & Guide.Outputs`) in `docs/25_OCR_스캔문서_텍스트추출.md`
- [x] T005 [P] [US2] Update `test_step_25_ocr_pdf_base_extracts_scanned_text` to assert `outputs/scanned_sample.pdf`, `신뢰도(score):`, and `원본 텍스트 완전 일치 여부: True` in `tests/test_lab_outputs.py`

---

## Phase 4: Polish & Cross-Cutting Verification

- [x] T006 Verify `py_compile -W error` and `<= 79` char line limit in `25_ocr_pdf_base.py` and `tests/test_lab_outputs.py`
- [x] T007 Run full offline test suite (`uv run pytest -m "not live_llm" -v`) and confirm all tests pass with zero untracked root files
