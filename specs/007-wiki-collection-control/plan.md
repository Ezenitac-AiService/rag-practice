# Implementation Plan: Explicit Count, Incremental Skip & Revision-Check Control

**Branch**: `007-wiki-collection-control` | **Date**: 2026-12-02 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/007-wiki-collection-control/spec.md)

## Summary

Extend `rag_helpers/wine_wiki.py` with `limit`, `skip_existing`, `changed_only` (MediaWiki `prop=revisions&rvprop=ids|timestamp` batch check), and `overwrite` modes; update `51_wine_wiki_base.py` to support `0` (reuse) or `1`–`12` explicit count collection across 12 wine topics; update `52_wine_wiki_rag.py` sidebar with saved count, `1`–`12` slider, 3-mode radio, and retriever/Chroma refresh; add `build_wine_pairing_prompt_template()` in `rag_helpers/rag_utils.py` and wire it into `52`, `54`, and `64` (sommelier mode); and add unit tests in `tests/test_wine_wiki.py` and `tests/test_rag_utils.py`.

## Technical Context

**Language/Version**: Python 3.12 (`requests`, `streamlit`, `langchain-chroma`, `pytest`)  
**Primary Dependencies**: Existing `pyproject.toml` packages (no new packages)  
**Storage**: `data/wine_wiki_articles.json`, `./chroma_db_wine`  
**Testing**: `tests/test_wine_wiki.py`, `tests/test_rag_utils.py`, 70-col check, `py_compile -W error`, `uv run pytest -v`  
**Constraints**: `51` MUST NOT import `rag_helpers/wine_wiki.py`; `51`, `52`, `54`, and `64` MUST remain <= 70 display columns; `build_rag_prompt_template()` strict refusal for `21`–`44` & `64` document mode MUST remain unchanged

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — Directly answers trainee questions on count & incremental updates.
- **II. Evidence-Based Decisions**: PASS — Grounded in MediaWiki Action API `prop=revisions&rvprop=ids|timestamp` and existing `data/wine_wiki_articles.json` schema.
- **III. Authentic Implementation**: PASS — Real MediaWiki API params and deterministic dependency-injected unit tests.
- **IV. Pragmatic TDD**: PASS — Unit tests for `limit`, `skip_existing`, and `changed_only` in `tests/test_wine_wiki.py`.
- **V. Multilingual Standards**: PASS — Korean UI/comments, English identifiers/specs.

## Implementation Phases

1. **Phase 1 — Helpers & Tests (`rag_helpers/wine_wiki.py`, `rag_helpers/rag_utils.py`, `tests/`)**: Add `build_wikipedia_revision_params`, `fetch_wikipedia_revisions`, `CollectionSummary`, `collect_wine_wiki_articles`, `build_wine_pairing_prompt_template`, and unit tests in `tests/test_wine_wiki.py` and `tests/test_rag_utils.py`.
2. **Phase 2 — Stage 51 Base (`51_wine_wiki_base.py`)**: Expand to 12 topics, add `0`/`1`–`12` input prompt with per-topic collection (saving live test fetches to `data/wine_wiki_base_sample.json` so the shared 12-article `data/wine_wiki_articles.json` snapshot is never truncated) and `<= 70` display columns.
3. **Phase 3 — Stage 52 Web App & Sommelier Prompt (`52_wine_wiki_rag.py`, `rag_helpers/rag_utils.py`, `54`, `64`)**: Add sidebar saved-count caption, `1`–`12` slider, 3-mode selector, and Windows-safe Chroma collection replacement (`delete(ids)` + `add_documents(docs)` + `load_wine_retriever.clear()`, avoiding `shutil.rmtree` SQLite locks); add `build_wine_pairing_prompt_template()` and wire it into `52`, `54`, and `64` (sommelier mode only) while preserving `<= 70` display columns.
4. **Phase 4 — Verification**: Run `quickstart.md` checks (`tests/test_wine_wiki.py`, `51` smoke test, 70-col check, `py_compile -W error`, `uv run pytest -v`).
