# Quickstart Validation Guide: Curriculum Lesson Edit Triage

**Feature**: `018-review-lesson-edits` | **Date**: 2026-12-04

## Prerequisites

- Working directory: repository root (`/home/silverwoods/DEV/CODE/python/27_RAG`)
- Virtual environment managed by `uv`
- Maintainer approval of the triage matrix in [data-model.md](data-model.md) before applying dispositions (`FR-006`)

## Validation Commands (Post-Application)

1. **Verify line-width (`<= 79` chars) and syntax compilation across all lab scripts**:

   ```bash
   uv run python -W error -m py_compile 35_web_doc_upload_rag.py 41_category_store_base.py
   ```

   Expected: exit code `0`, and `0` lines exceeding `79` characters in either file.

2. **Execute Stage 41 standalone script directly**:

   ```bash
   uv run python 41_category_store_base.py
   ```

   Expected: prints `policy=5개, menu=5개`, re-ingestion `5개 -> 5개 (중복 누적 없음)`, and both `'policy'` and `'menu'` isolated search results.

3. **Run offline automated test suite and GFM Markdown checks**:

   ```bash
   uv run pytest -m "not live_llm" -v
   ```

   Expected: all offline tests pass (`88` passed, `1` deselected), including `test_step_41_and_43_to_47_cli_outputs_match_lesson_topics` and `tests/test_markdown_gfm.py`.

4. **Verify out-of-scope tooling files remain untouched (`FR-008`)**:

   ```bash
   git status --short
   ```

   Expected: `.agents/skills/*` and `.specify/*` retain their pre-triage state without unintended reverts or edits.
