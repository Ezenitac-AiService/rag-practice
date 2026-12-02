# Phase 0 Research: Explicit Count, Incremental Skip & Revision-Check Control

**Feature**: `007-wiki-collection-control`  
**Date**: 2026-12-02

## 1. MediaWiki Action API Findings

- **Single-batch revision check**: `GET https://en.wikipedia.org/w/api.php` with `action=query&format=json&titles=A|B|...&prop=revisions&rvprop=ids|timestamp&redirects=1` returns `revid` and ISO-8601 `timestamp` for up to 50 titles in **1 HTTP request** without downloading full article text.
- **Per-title extract fetch**: `prop=extracts&explaintext=1&redirects=1` is requested per title (already established in `rag_helpers/wine_wiki.py:55`), because MediaWiki caps multi-title full-extract responses.
- **Existing snapshot schema (`data/wine_wiki_articles.json`)**: Contains 12 entries with keys `['title', 'url', 'extract', 'fetched_at']` (no `revid` yet). Comparing `remote_timestamp > local_fetched_at` handles legacy snapshots seamlessly, while newly fetched entries also record `revid`.

## 2. Backward Compatibility

- `54_wine_sommelier_vision_rag.py` and `64_voice_rag_chatbot.py` call `load_wine_wiki_snapshot` and `articles_to_documents`; neither breaks when adding optional `limit` / `collect_wine_wiki_articles` to `rag_helpers/wine_wiki.py`.
- Existing 3 tests in `tests/test_wine_wiki.py` remain valid.
