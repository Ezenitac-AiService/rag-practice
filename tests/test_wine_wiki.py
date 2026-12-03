"""Tests for English Wine Wiki collector and snapshot loader (rag_helpers/wine_wiki.py)."""

from rag_helpers.wine_wiki import (
    DEFAULT_WINE_TOPICS,
    WIKIPEDIA_USER_AGENT,
    articles_to_documents,
    build_wikipedia_query_params,
    build_wikipedia_revision_params,
    collect_wine_wiki_articles,
    load_wine_wiki_snapshot,
    save_wine_wiki_snapshot,
)


def test_default_wine_topics_and_user_agent_defined():
    """Curated wine/pairing topics and Wikimedia-compliant User-Agent must be present."""
    assert len(DEFAULT_WINE_TOPICS) >= 35
    assert "Wine and food matching" in DEFAULT_WINE_TOPICS
    assert "Cabernet Sauvignon" in DEFAULT_WINE_TOPICS
    assert "27-RAG" in WIKIPEDIA_USER_AGENT or "27_RAG" in WIKIPEDIA_USER_AGENT
    bundled = load_wine_wiki_snapshot("data/wine_wiki_articles.json")
    assert len(bundled) >= 35


def test_build_wikipedia_query_params_uses_plaintext_extracts():
    """Wikipedia Action API params must request plain-text extracts."""
    params = build_wikipedia_query_params(["Cabernet Sauvignon", "Merlot"])
    assert params["action"] == "query"
    assert params["prop"] == "extracts"
    assert params["explaintext"] == "1"
    assert params["format"] == "json"
    assert "Cabernet Sauvignon|Merlot" in params["titles"]


def test_snapshot_roundtrip_and_document_conversion(tmp_path):
    """Saving, loading, and chunking WineWikiEntry records preserves metadata."""
    sample_articles = [
        {
            "title": "Cabernet Sauvignon",
            "url": "https://en.wikipedia.org/wiki/Cabernet_Sauvignon",
            "extract": "Cabernet Sauvignon is a full-bodied red wine that pairs well with grilled steak and lamb.",
            "fetched_at": "2026-12-01T00:00:00Z",
        }
    ]
    out_path = save_wine_wiki_snapshot(sample_articles, tmp_path / "wine.json")
    loaded = load_wine_wiki_snapshot(out_path)
    assert loaded == sample_articles

    docs = articles_to_documents(loaded, chunk_size=300, chunk_overlap=30)
    assert len(docs) >= 1
    assert "grilled steak" in docs[0].page_content
    assert docs[0].metadata["source"] == "Cabernet Sauvignon"
    assert docs[0].metadata["url"] == "https://en.wikipedia.org/wiki/Cabernet_Sauvignon"


def test_build_wikipedia_revision_params():
    """Revision metadata params must request ids and timestamp in batch."""
    params = build_wikipedia_revision_params(["Cabernet Sauvignon", "Merlot"])
    assert params["action"] == "query"
    assert params["prop"] == "revisions"
    assert params["rvprop"] == "ids|timestamp"
    assert "Cabernet Sauvignon|Merlot" in params["titles"]


def test_collect_wine_wiki_skip_existing_and_limit(tmp_path):
    """skip_existing skips cached titles and respects limit without extra fetches."""
    snap = tmp_path / "wine.json"
    save_wine_wiki_snapshot(
        [
            {
                "title": "Wine and food matching",
                "url": "https://en.wikipedia.org/wiki/Wine_and_food_matching",
                "extract": "Existing text",
                "fetched_at": "2026-12-01T00:00:00Z",
            }
        ],
        snap,
    )
    fetched_calls = []

    def fake_fetcher(titles, **_kwargs):
        fetched_calls.append(list(titles))
        return [
            {
                "title": t,
                "url": f"https://en.wikipedia.org/wiki/{t.replace(' ', '_')}",
                "extract": f"Extract for {t}",
                "fetched_at": "2026-12-02T00:00:00Z",
                "revid": "200",
            }
            for t in titles
        ]

    summary = collect_wine_wiki_articles(
        snap,
        titles=["Wine and food matching", "Cabernet Sauvignon", "Merlot"],
        limit=2,
        mode="skip_existing",
        _article_fetcher=fake_fetcher,
    )
    assert fetched_calls == [["Cabernet Sauvignon"]]
    assert summary.fetched_count == 1
    assert summary.skipped_count == 1
    assert summary.updated_count == 0
    assert len(summary.articles) == 2


def test_collect_wine_wiki_changed_only_detects_updates(tmp_path):
    """changed_only re-fetches only titles whose revid or timestamp is newer."""
    snap = tmp_path / "wine.json"
    save_wine_wiki_snapshot(
        [
            {
                "title": "Cabernet Sauvignon",
                "url": "https://en.wikipedia.org/wiki/Cabernet_Sauvignon",
                "extract": "Old extract",
                "fetched_at": "2026-12-01T00:00:00Z",
                "revid": "100",
            },
            {
                "title": "Merlot",
                "url": "https://en.wikipedia.org/wiki/Merlot",
                "extract": "Unchanged extract",
                "fetched_at": "2026-12-01T00:00:00Z",
            },
        ],
        snap,
    )
    fetched_calls = []

    def fake_revisions(_titles, **_kwargs):
        return {
            "Cabernet Sauvignon": {"revid": "101", "timestamp": "2026-12-02T00:00:00Z"},
            "Merlot": {"revid": "55", "timestamp": "2026-11-30T00:00:00Z"},
        }

    def fake_fetcher(titles, **_kwargs):
        fetched_calls.append(list(titles))
        return [
            {
                "title": t,
                "url": f"https://en.wikipedia.org/wiki/{t.replace(' ', '_')}",
                "extract": "Updated extract",
                "fetched_at": "2026-12-02T01:00:00Z",
                "revid": "101",
            }
            for t in titles
        ]

    summary = collect_wine_wiki_articles(
        snap,
        titles=["Cabernet Sauvignon", "Merlot"],
        limit=2,
        mode="changed_only",
        _revision_fetcher=fake_revisions,
        _article_fetcher=fake_fetcher,
    )
    assert fetched_calls == [["Cabernet Sauvignon"]]
    assert summary.updated_count == 1
    assert summary.skipped_count == 1
    assert summary.fetched_count == 0
    by_title = {a["title"]: a for a in summary.articles}
    assert by_title["Cabernet Sauvignon"]["extract"] == "Updated extract"
    assert by_title["Merlot"]["extract"] == "Unchanged extract"


def test_ensure_wine_vectorstore_populated_fills_empty_store(tmp_path):
    """비어 있는 Chroma 저장소(폴더만 존재하는 경우 포함)에 스냅샷 문서를 자동 색인한다."""
    from rag_helpers.wine_wiki import ensure_wine_vectorstore_populated

    snap = tmp_path / "wine.json"
    save_wine_wiki_snapshot(
        [
            {
                "title": "Malbec",
                "url": "https://en.wikipedia.org/wiki/Malbec",
                "extract": "Malbec pairs well with steak and grilled meats.",
                "fetched_at": "2026-12-03T00:00:00Z",
            }
        ],
        snap,
    )

    class _MemStore:
        def __init__(self):
            self.docs = []

        def get(self, limit=1):
            return {"ids": ["id1"] if self.docs else []}

        def add_documents(self, docs):
            self.docs.extend(docs)

    store = _MemStore()
    added_first = ensure_wine_vectorstore_populated(store, snap)
    added_second = ensure_wine_vectorstore_populated(store, snap)
    assert added_first == 1
    assert added_second == 0
    assert len(store.docs) == 1
    assert store.docs[0].metadata["source"] == "Malbec"
