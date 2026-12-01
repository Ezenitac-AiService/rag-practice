"""English Wine Wiki collector and local snapshot helpers for Stages 14-15 and 18."""

from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any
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
]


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


def fetch_wikipedia_articles(
    titles: list[str] | None = None,
    *,
    timeout: int = 15,
) -> list[dict[str, str]]:
    """Fetch plain-text extracts from en.wikipedia.org/w/api.php with compliant User-Agent."""
    target_titles = titles or DEFAULT_WINE_TOPICS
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
            articles.append(
                {
                    "title": title,
                    "url": f"https://en.wikipedia.org/wiki/{slug}",
                    "extract": extract,
                    "fetched_at": fetched_at,
                }
            )
    return articles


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
