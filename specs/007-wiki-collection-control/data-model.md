# Data Model & Contracts: Wine Wiki Collection Control

**Feature**: `007-wiki-collection-control`  
**Date**: 2026-12-02

## 1. `rag_helpers/wine_wiki.py` Additions

```python
CollectionMode = Literal["skip_existing", "changed_only", "overwrite"]

@dataclass(frozen=True)
class CollectionSummary:
    articles: list[dict[str, str]]
    fetched_count: int
    updated_count: int
    skipped_count: int
```

- `build_wikipedia_revision_params(titles: list[str]) -> dict[str, str]`
- `fetch_wikipedia_revisions(titles: list[str], *, timeout: int = 15, _getter=None) -> dict[str, dict[str, str]]`
- `collect_wine_wiki_articles(snapshot_path, *, titles=None, limit=None, mode="skip_existing", timeout=15, _article_fetcher=None, _revision_fetcher=None) -> CollectionSummary`

## 2. Article Record Schema (`data/wine_wiki_articles.json`)

- `title`: `str`
- `url`: `str`
- `extract`: `str`
- `fetched_at`: `str` (UTC ISO-8601 `YYYY-MM-DDTHH:MM:SSZ`)
- `revid`: `str` (optional on legacy snapshots; populated on new fetches)

## 3. `rag_helpers/rag_utils.py` Addition

- `build_wine_pairing_prompt_template() -> ChatPromptTemplate`: Instructs the LLM to reason from retrieved Wine Wiki pairing principles (acidity, bubbles, tannins, body, flavor/texture) for any requested dish (including Korean dishes), cite the retrieved wines, and explicitly note missing attributes (like exact retail price) without refusing the whole pairing answer.
