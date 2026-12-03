# Data Model: Step 23 Pedagogical Code Comments Enhancement

**Feature**: `011-step23-pedagogical-comments` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/011-step23-pedagogical-comments/spec.md)

## Entities

### Annotated Lesson Block

Represents a recently added or modified code block requiring beginner-friendly Korean inline comments while keeping executable statements unchanged.

| Target File | Target Block / Function | Required Korean Explanations |
| --- | --- | --- |
| `23_modern_pdf_rag.py` | Section `1)` PDF extraction & baseline loading | `use_ocr=False` (text PDF, avoids RapidOCR warning), `page_chunks=True` (per-page dict list), `"\n\n".join(...)` (full Markdown), direct `pymupdf` `Document` creation (avoids `langchain-community` `DeprecationWarning`, `0`-based `page` metadata) |
| `23_modern_pdf_rag.py` | Section `2)` metadata & table-page comparison | `select_sample_metadata_chunk` (skip `{}` cover), `find_first_table_page_index` (`None` vs `target_idx + 1` page number), `page_md_chunks` metadata fallback, `format_comparison_excerpt` (`10` lines / `400` chars cap, `prefer_table`), `splitlines()` output loop |
| `rag_helpers/rag_utils.py` | `select_sample_metadata_chunk` | Empty-list `ValueError` guard, `enumerate(chunks)` meaning, `(idx, chunk)` tuple return, `if chunk.metadata:` truthiness check, `(0, chunks[0])` fallback |
| `rag_helpers/rag_utils.py` | `find_first_table_page_index` | Fast `"|"` pre-check before regex, `_MARKDOWN_TABLE_SEP_RE.search`, `0`-based index return vs `None` when no table exists |
| `rag_helpers/rag_utils.py` | `format_comparison_excerpt` | `splitlines()` + `strip()` blank-line filtering, `prefer_table` + `lstrip().startswith("|")` table-start scan, `lines[start_idx : start_idx + max_lines]` slicing, `truncated` flag, `max_chars` cut + `"..."` suffix |
| `tests/test_rag_utils.py` | 4 new Step 23 unit tests | Plain-Korean inline comments explaining what edge case each test protects and why |
