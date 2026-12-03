# Research: Step 23 Pedagogical Code Comments Enhancement

**Feature**: `011-step23-pedagogical-comments` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/011-step23-pedagogical-comments/spec.md)

## Research Summary

### 1. Pedagogical Comment Standard in Repository (`Constitution v1.2.0`)

- **Decision**: Follow the project's established beginner-friendly Korean comment style (exemplified by `_MARKDOWN_TABLE_SEP_RE` in `rag_helpers/rag_utils.py` and earlier lessons `11`–`22`): explain *why* each step exists, *what* non-obvious parameters/syntax do, and define unavoidable technical terms inline in plain Korean for non-CS beginners.
- **Rationale**: Constitution Principle I & V mandate plain-Korean comments accessible to high-school-level non-CS job seekers, while preserving existing English docstrings and unrelated comments.
- **Alternatives considered**:
  - Brief 1-line "what" comments only: Rejected because beginners need *why* context (e.g., why `use_ocr=False` avoids Windows 10 RapidOCR warnings, why `0`-based Python index maps to `target_idx + 1` human page number, why `prefer_table` scans for `"|"`).

### 2. Target Scope & Comment-Only Safety

- **Decision**: Restrict edits strictly to inline Korean comments in:
  1. `23_modern_pdf_rag.py` (sections `1)` and `2)` added in Feature `010`)
  2. `rag_helpers/rag_utils.py` (`select_sample_metadata_chunk`, `find_first_table_page_index`, `format_comparison_excerpt`)
  3. `tests/test_rag_utils.py` (the 4 new unit tests added in Feature `010`)
- **Rationale**: Ensures zero runtime behavior changes, zero signature changes, and clean verification via `py_compile` + `pytest -v`.
- **Alternatives considered**:
  - Refactoring code structure alongside comments: Rejected per `FR-004` to guarantee exact behavioral invariance.
