# Data Model: Step 23 Table-Page & Metadata Comparison Output

**Feature**: `010-modern-pdf-table-comparison` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/010-modern-pdf-table-comparison/spec.md)

## Entities & Helper Contracts

### 1. Table Page Candidate

Represents a page index (0-based) within a PDF whose Markdown extraction contains a Markdown table (`|...|` and `|---`).

| Field | Constraint | Notes |
| --- | --- | --- |
| `page_index` | `int >= 0` or `None` | 0-based index matching both `baseline_docs[idx]` and `page_items[idx]` |
| `has_table` | `bool` | `True` when Markdown text contains both pipe rows (`\|`) and separator (`\|---`) |
| `fallback_index` | `0` (or first non-empty page) | Used when `page_index is None` (no table found) with a Korean fallback notice |

### 2. Comparison Sample Pair

Paired preview comparing Lesson 22 plain text and Lesson 23 Markdown structure for the same `page_index`.

| Field | Constraint | Notes |
| --- | --- | --- |
| `page_number_display` | `int >= 1` (`page_index + 1`) | Human-friendly 1-based page number shown in console header |
| `baseline_metadata` | `dict` (`source`, `page`, `total_pages`) | From `baseline_docs[page_index].metadata` |
| `baseline_excerpt` | `str`, `<= 10` lines and `<= 400` chars (+ `...`) | Plain text from `baseline_docs[page_index].page_content` |
| `modern_metadata` | `dict` (non-empty `h1`/`h2`/`h3` when available) | From `split_markdown_with_headers(page_markdown)` or `select_sample_metadata_chunk` |
| `modern_excerpt` | `str`, `<= 10` lines and `<= 400` chars (+ `...`) | Focused around Markdown table region when `has_table` is `True` |

### 3. Sample Metadata Selection

| Field | Constraint | Notes |
| --- | --- | --- |
| `sample_chunk` | `Document` | First chunk in `modern_chunks` with `bool(chunk.metadata) == True`; falls back to `modern_chunks[0]` if all empty |
| `sample_chunk_index` | `int >= 0` | 0-based index of the selected representative chunk |
