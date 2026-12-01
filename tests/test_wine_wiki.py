"""Tests for English Wine Wiki collector and snapshot loader (rag_helpers/wine_wiki.py)."""

from rag_helpers.wine_wiki import (
    DEFAULT_WINE_TOPICS,
    WIKIPEDIA_USER_AGENT,
    articles_to_documents,
    build_wikipedia_query_params,
    load_wine_wiki_snapshot,
    save_wine_wiki_snapshot,
)


def test_default_wine_topics_and_user_agent_defined():
    """Curated wine/pairing topics and Wikimedia-compliant User-Agent must be present."""
    assert len(DEFAULT_WINE_TOPICS) >= 10
    assert "Wine and food matching" in DEFAULT_WINE_TOPICS
    assert "Cabernet Sauvignon" in DEFAULT_WINE_TOPICS
    assert "27-RAG" in WIKIPEDIA_USER_AGENT or "27_RAG" in WIKIPEDIA_USER_AGENT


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
