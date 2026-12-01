"""Tests for persistent category vector store (rag_helpers/category_store.py)."""

import math
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from rag_helpers.category_store import CategoryVectorStore, sanitize_collection_name


class LocalTrigramEmbeddings(Embeddings):
    """Lightweight deterministic local character-trigram embeddings for fast Chroma tests."""

    def __init__(self, dims: int = 64) -> None:
        self.dims = dims

    def _embed(self, text: str) -> list[float]:
        vec = [0.0] * self.dims
        normalized = text.lower().strip()
        if not normalized:
            return vec
        for i in range(max(1, len(normalized) - 2)):
            gram = normalized[i : i + 3]
            idx = sum(ord(ch) for ch in gram) % self.dims
            vec[idx] += 1.0
        norm = math.sqrt(sum(v * v for v in vec)) or 1.0
        return [v / norm for v in vec]

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self._embed(t) for t in texts]

    def embed_query(self, text: str) -> list[float]:
        return self._embed(text)


def test_sanitize_collection_name_handles_korean_and_special_chars():
    """Arbitrary Korean/English category names map to valid Chroma collection names."""
    name1 = sanitize_collection_name("사내 규정")
    name2 = sanitize_collection_name("인사/복리후생!")
    assert name1 != name2
    assert len(name1) >= 3
    assert all(c.isalnum() or c in "_-" for c in name1)


def test_create_list_upsert_and_reload_persistence(tmp_path):
    """Categories and chunks persist across CategoryVectorStore reloads."""
    embeddings = LocalTrigramEmbeddings()
    store1 = CategoryVectorStore(tmp_path, embeddings)
    store1.create_category("카페 메뉴")
    assert "카페 메뉴" in store1.list_categories()

    chunks = [
        Document(page_content="아메리카노 가격은 4500원입니다.", metadata={"location": "p1"}),
        Document(page_content="말차 라떼 가격은 6000원입니다.", metadata={"location": "p2"}),
    ]
    count = store1.upsert_document_chunks("카페 메뉴", "menu.txt", chunks)
    assert count == 2

    # Reload from disk in a fresh CategoryVectorStore instance
    store2 = CategoryVectorStore(tmp_path, embeddings)
    assert "카페 메뉴" in store2.list_categories()
    stats = store2.get_category_stats("카페 메뉴")
    assert stats["document_count"] == 2
    assert stats["sources"] == ["menu.txt"]

    results = store2.query_category("카페 메뉴", "아메리카노 가격", k=2)
    assert len(results) >= 1
    assert any("4500원" in doc.page_content for doc in results)


def test_idempotent_reupload_replaces_same_filename_chunks(tmp_path):
    """Re-uploading the same filename in a category replaces old chunks without duplication."""
    embeddings = LocalTrigramEmbeddings()
    store = CategoryVectorStore(tmp_path, embeddings)
    store.create_category("제품 안내")

    v1 = [
        Document(page_content="구버전 가격 10000원", metadata={"location": "p1"}),
        Document(page_content="구버전 보증 1년", metadata={"location": "p2"}),
    ]
    store.upsert_document_chunks("제품 안내", "guide.txt", v1)
    assert store.get_category_stats("제품 안내")["document_count"] == 2

    v2 = [Document(page_content="신버전 가격 12000원", metadata={"location": "p1"})]
    new_count = store.upsert_document_chunks("제품 안내", "guide.txt", v2)
    assert new_count == 1

    stats = store.get_category_stats("제품 안내")
    assert stats["document_count"] == 1
    assert stats["sources"] == ["guide.txt"]

    results = store.query_category("제품 안내", "가격", k=4)
    joined = "\n".join(doc.page_content for doc in results)
    assert "12000원" in joined
    assert "10000원" not in joined
