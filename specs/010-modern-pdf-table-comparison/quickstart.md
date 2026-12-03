# Quickstart Validation Guide: Step 23 Table-Page & Metadata Comparison Output

**Feature**: `010-modern-pdf-table-comparison` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/spec.md) | **Contract**: [comparison-output-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/contracts/comparison-output-contract.md)

## Validation Steps

### 1. Run Unit & Integration Tests (TDD & Regression)

```bash
uv run pytest tests/test_rag_utils.py tests/test_markdown_gfm.py -v
```

**Expected Outcome**:
- New `rag_utils` tests pass for: non-empty metadata chunk selection, table-page index detection, bounded excerpt formatting (including table focus & truncation), and no-table fallback.
- `tests/test_markdown_gfm.py` passes (`docs/23_현대적_마크다운_PDF_RAG.md` preserves its introduction Mermaid diagram and GFM rules).

### 2. Run Full Repository Compile & Test Suite

```bash
uv run python -W error -m py_compile [1-6][0-9]_*.py && uv run pytest -v
```

### 3. Run Lesson 23 End-to-End Check

```bash
uv run python 23_modern_pdf_rag.py
```

**Expected Outcome**:
- Zero `Warning: RapidOCR is missing` messages.
- Zero `langchain-community` `DeprecationWarning` messages.
- Section `2)` prints non-empty `h1`/`h2`/`h3` metadata and a bounded side-by-side table-page comparison (`22단계` plain text vs `23단계` Markdown table).
- Section `4)` completes RAG Q&A and out-of-scope refusal normally.
