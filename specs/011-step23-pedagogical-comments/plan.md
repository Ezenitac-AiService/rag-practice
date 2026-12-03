# Implementation Plan: Step 23 Pedagogical Code Comments Enhancement

**Branch**: `011-step23-pedagogical-comments` | **Date**: 2026-12-03 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/011-step23-pedagogical-comments/spec.md)  
**Input**: Feature specification from `/specs/011-step23-pedagogical-comments/spec.md`

## Summary

Add clear, beginner-friendly Korean inline comments to all code added or modified in Feature `010` across `23_modern_pdf_rag.py`, `rag_helpers/rag_utils.py` (`select_sample_metadata_chunk`, `find_first_table_page_index`, `format_comparison_excerpt`), and `tests/test_rag_utils.py`, explaining *why* each step exists and *what* unavoidable technical terms/constructs mean for non-CS-major learners while keeping all runtime logic, signatures, and existing docstrings untouched.

## Technical Context

**Language/Version**: Python 3.12 (`uv` environment)  
**Primary Dependencies**: None added (comment-only changes)  
**Storage**: N/A  
**Testing**: `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py && uv run pytest -v` (`56` existing tests)  
**Target Platform**: Windows 10 and Ubuntu Linux  
**Project Type**: Educational RAG curriculum repository  
**Performance Goals**: Zero runtime impact  
**Constraints**: Must comply with Constitution `v1.2.0` Principle I (non-CS beginner clarity), Principle V (Korean comments + English code), and `FR-004` (zero behavioral/signature changes)  
**Scale/Scope**: 3 Python files (`23_modern_pdf_rag.py`, `rag_helpers/rag_utils.py`, `tests/test_rag_utils.py`)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Target Audience & Pedagogical Clarity**: PASS — Directly addresses non-CS-major comprehension of Step 23 and `rag_utils.py` helpers.
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — Grounded in Constitution `v1.2.0` standards and existing `_MARKDOWN_TABLE_SEP_RE` comment baseline.
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — No mocks or workarounds; real test suite verifies invariance.
- **IV. Pragmatic Test-Driven Development (TDD)**: PASS — Comment-only change preserves all existing TDD tests (`56` tests) verified after edits.
- **V. Multilingual & Pedagogical Code Standards**: PASS — Plain-Korean comments added without altering English identifiers or docstrings.

*Post-Phase 1 Re-Check*: All gates remain PASS.

## Project Structure

### Documentation (this feature)

```text
specs/011-step23-pedagogical-comments/
├── plan.md
├── research.md
├── data-model.md
└── quickstart.md
```

### Source Code (repository root)

```text
23_modern_pdf_rag.py          # Beginner Korean comments on sections 1) and 2)
rag_helpers/rag_utils.py      # Beginner Korean comments inside 3 Step-23 helper methods
tests/test_rag_utils.py       # Concise Korean comments on the 4 new unit tests
```

**Structure Decision**: Edit only the 3 Python files touched in Feature `010` to add Korean pedagogical comments; no new files or refactoring.

## Complexity Tracking

No Constitution violations or extra architectural complexity introduced.
