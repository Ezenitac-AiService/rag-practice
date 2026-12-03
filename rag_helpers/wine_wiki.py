"""English Wine Wiki collector and local snapshot helpers for Stages 14-15 and 18."""

from dataclasses import dataclass
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any, Literal
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
import requests

from rag_helpers.rag_utils import filter_non_empty_chunks

WIKIPEDIA_API_URL = "https://en.wikipedia.org/w/api.php"
WIKIPEDIA_USER_AGENT = "27-RAG-Curriculum/1.0 (https://github.com/example/27_RAG; edu@example.com) requests"

DEFAULT_WINE_TOPICS: list[str] = [
    "Wine and food matching",
    "Cabernet Sauvignon",
    "Merlot",
    "Pinot noir",
    "Syrah",
    "Malbec",
    "Chardonnay",
    "Sauvignon blanc",
    "Riesling",
    "Champagne",
    "Prosecco",
    "Chianti",
    "Bordeaux wine",
    "Burgundy wine",
    "Rioja wine",
    "Barolo",
    "Brunello di Montalcino",
    "Napa Valley AVA",
    "Rhône wine",
    "Mosel (wine region)",
    "Tuscany wine",
    "Rosé",
    "Sparkling wine",
    "Port wine",
    "Sherry",
    "Ice wine",
    "Tempranillo",
    "Sangiovese",
    "Nebbiolo",
    "Grenache",
    "Zinfandel",
    "Pinot gris",
    "Gewürztraminer",
    "Viognier",
    "Terroir",
    "Tannin",
    "Winemaking",
    "Wine tasting",
    "Decanter",
    "Sommelier",
]


CollectionMode = Literal["skip_existing", "changed_only", "overwrite"]


@dataclass(frozen=True)
class CollectionSummary:
    """Result summary for explicit-count and incremental Wine Wiki collection."""

    articles: list[dict[str, str]]
    fetched_count: int
    updated_count: int
    skipped_count: int


def build_wikipedia_query_params(titles: list[str]) -> dict[str, str]:
    """Build MediaWiki Action API parameters for plain-text article extracts."""
    return {
        "action": "query",
        "format": "json",
        "titles": "|".join(titles),
        "prop": "extracts",
        "explaintext": "1",
        "redirects": "1",
    }


def build_wikipedia_revision_params(titles: list[str]) -> dict[str, str]:
    """Build MediaWiki Action API parameters for batch revision id/timestamp checks."""
    return {
        "action": "query",
        "format": "json",
        "titles": "|".join(titles),
        "prop": "revisions",
        "rvprop": "ids|timestamp",
        "redirects": "1",
    }


def fetch_wikipedia_revisions(
    titles: list[str],
    *,
    timeout: int = 15,
    _getter=None,
) -> dict[str, dict[str, str]]:
    """Fetch latest revision id and UTC timestamp for titles in one batch call."""
    if not titles:
        return {}
    getter = _getter or requests.get
    headers = {"User-Agent": WIKIPEDIA_USER_AGENT}
    resp = getter(
        WIKIPEDIA_API_URL,
        headers=headers,
        params=build_wikipedia_revision_params(titles),
        timeout=timeout,
    )
    resp.raise_for_status()
    payload: dict[str, Any] = resp.json()
    query_data = payload.get("query", {})
    alias_to_canonical: dict[str, str] = {}
    for entry in query_data.get("normalized", []) + query_data.get("redirects", []):
        alias_to_canonical[str(entry.get("from", ""))] = str(entry.get("to", ""))

    revisions_by_title: dict[str, dict[str, str]] = {}
    for page_info in query_data.get("pages", {}).values():
        title = str(page_info.get("title", "")).strip()
        revs = page_info.get("revisions") or []
        if not title or not revs:
            continue
        latest = revs[0]
        meta = {
            "revid": str(latest.get("revid", "")).strip(),
            "timestamp": str(latest.get("timestamp", "")).strip(),
            "canonical_title": title,
        }
        revisions_by_title[title] = meta

    # 요청한 원래 제목(리다이렉트 전 별칭)으로도 조회할 수 있게 매핑을 보완합니다.
    for req_title in titles:
        canonical = alias_to_canonical.get(req_title, req_title)
        if canonical in revisions_by_title:
            revisions_by_title.setdefault(req_title, revisions_by_title[canonical])
    return revisions_by_title


def fetch_wikipedia_articles(
    titles: list[str] | None = None,
    *,
    limit: int | None = None,
    timeout: int = 15,
) -> list[dict[str, str]]:
    """Fetch plain-text extracts from en.wikipedia.org/w/api.php with compliant User-Agent."""
    target_titles = (titles or DEFAULT_WINE_TOPICS)[:limit]
    rev_map = fetch_wikipedia_revisions(target_titles, timeout=timeout)
    headers = {"User-Agent": WIKIPEDIA_USER_AGENT}
    fetched_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    articles: list[dict[str, str]] = []

    # MediaWiki prop=extracts는 전체 본문 요청 시 한 번에 1개 문서만 안정적으로 반환하므로 제목별로 순회 요청합니다.
    for title_query in target_titles:
        params = build_wikipedia_query_params([title_query])
        resp = requests.get(WIKIPEDIA_API_URL, headers=headers, params=params, timeout=timeout)
        resp.raise_for_status()
        payload: dict[str, Any] = resp.json()
        pages = payload.get("query", {}).get("pages", {})
        for page_info in pages.values():
            title = str(page_info.get("title", "")).strip()
            extract = str(page_info.get("extract", "")).strip()
            if not title or not extract:
                continue
            slug = title.replace(" ", "_")
            rev_meta = rev_map.get(title) or rev_map.get(title_query) or {}
            record: dict[str, str] = {
                "title": title,
                "url": f"https://en.wikipedia.org/wiki/{slug}",
                "extract": extract,
                "fetched_at": fetched_at,
            }
            if rev_meta.get("revid"):
                record["revid"] = rev_meta["revid"]
            articles.append(record)
    return articles


def collect_wine_wiki_articles(
    snapshot_path: str | Path,
    *,
    titles: list[str] | None = None,
    limit: int | None = None,
    mode: CollectionMode = "skip_existing",
    timeout: int = 15,
    _article_fetcher=None,
    _revision_fetcher=None,
) -> CollectionSummary:
    """Collect Wine Wiki articles with explicit count, incremental skip, or revision-change checks."""
    snap_path = Path(snapshot_path)
    existing_articles = load_wine_wiki_snapshot(snap_path) if snap_path.exists() else []
    by_key: dict[str, dict[str, str]] = {
        a["title"].strip().casefold(): dict(a)
        for a in existing_articles
        if a.get("title")
    }
    target_titles = (titles or DEFAULT_WINE_TOPICS)[:limit]
    article_fetcher = _article_fetcher or fetch_wikipedia_articles
    revision_fetcher = _revision_fetcher or fetch_wikipedia_revisions

    to_fetch: list[str] = []
    skipped = 0
    if mode == "overwrite":
        to_fetch = list(target_titles)
    elif mode == "skip_existing":
        for t in target_titles:
            if t.strip().casefold() in by_key:
                skipped += 1
            else:
                to_fetch.append(t)
    elif mode == "changed_only":
        rev_map = revision_fetcher(target_titles, timeout=timeout)
        for t in target_titles:
            existing = by_key.get(t.strip().casefold())
            if existing is None:
                to_fetch.append(t)
                continue
            remote = rev_map.get(t) or rev_map.get(existing.get("title", ""))
            if not remote:
                skipped += 1
                continue
            local_revid = str(existing.get("revid", "")).strip()
            remote_revid = str(remote.get("revid", "")).strip()
            remote_ts = str(remote.get("timestamp", "")).strip()
            local_ts = str(existing.get("fetched_at", "")).strip()
            is_changed = (
                (local_revid != remote_revid)
                if (local_revid and remote_revid)
                else (bool(remote_ts) and remote_ts > local_ts)
            )
            if is_changed:
                to_fetch.append(t)
            else:
                skipped += 1
    else:
        raise ValueError(f"지원하지 않는 수집 모드입니다: {mode}")

    fetched_items = article_fetcher(to_fetch, timeout=timeout) if to_fetch else []
    fetched_count = 0
    updated_count = 0
    for item in fetched_items:
        key = item["title"].strip().casefold()
        if key in by_key:
            updated_count += 1
        else:
            fetched_count += 1
        by_key[key] = item

    merged = list(by_key.values())
    if fetched_items or not snap_path.exists():
        save_wine_wiki_snapshot(merged, snap_path)
    return CollectionSummary(
        articles=merged,
        fetched_count=fetched_count,
        updated_count=updated_count,
        skipped_count=skipped,
    )


def save_wine_wiki_snapshot(articles: list[dict[str, str]], output_path: str | Path) -> Path:
    """Save collected Wine Wiki articles to a UTF-8 JSON snapshot file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(articles, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def load_wine_wiki_snapshot(snapshot_path: str | Path) -> list[dict[str, str]]:
    """Load locally cached Wine Wiki articles from JSON."""
    path = Path(snapshot_path)
    if not path.exists():
        raise FileNotFoundError(
            f"와인 위키 데이터 파일을 찾을 수 없습니다: '{path}'. "
            "수집 스크립트를 실행해 데이터를 먼저 저장해 주세요."
        )
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("와인 위키 JSON 형식이 올바르지 않습니다.")
    return [dict(item) for item in data]


def articles_to_documents(
    articles: list[dict[str, str]],
    *,
    chunk_size: int = 700,
    chunk_overlap: int = 50,
) -> list[Document]:
    """Convert Wine Wiki article records into chunked LangChain Documents."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    all_docs: list[Document] = []
    for article in articles:
        title = article.get("title", "").strip()
        extract = article.get("extract", "").strip()
        url = article.get("url", "").strip()
        fetched_at = article.get("fetched_at", "").strip()
        if not title or not extract:
            continue
        chunks = splitter.create_documents(
            [extract],
            metadatas=[{"source": title, "url": url, "fetched_at": fetched_at}],
        )
        all_docs.extend(chunks)
    return filter_non_empty_chunks(all_docs)


def ensure_wine_vectorstore_populated(
    vectorstore,
    snapshot_path: str | Path,
    *,
    chunk_size: int = 700,
    chunk_overlap: int = 50,
) -> int:
    """Populate an empty Wine Wiki Chroma store from the local JSON snapshot."""
    # 폴더(./chroma_db_wine)만 이미 존재하고 내부 벡터가 0건인 경우에도 검색이 비지 않도록
    # get(limit=1)으로 실제 저장된 문서 ID가 있는지 확인한 뒤 비어 있으면 스냅샷을 색인합니다.
    if vectorstore.get(limit=1).get("ids"):
        return 0
    articles = load_wine_wiki_snapshot(snapshot_path)
    docs = articles_to_documents(
        articles,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    if not docs:
        return 0
    vectorstore.add_documents(docs)
    return len(docs)
