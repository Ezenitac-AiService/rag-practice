"""
Lesson 51: Standalone English Wikipedia & Cross-Lingual Chroma Search
Base.
"""

import json
from pathlib import Path
import requests
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

# ====================================================================
# [51단계] 영문 Wikipedia 수집 & 교차언어(한→영) 검색 기초 (단일 파일)
# - 공용 헬퍼(wine_wiki.py) 없이 Wikipedia API 호출, JSON 스냅샷,
#   Chroma 검색을 직접 작성합니다.
# - 0(또는 Enter) 입력 시 기존 스냅샷을 재사용하고, 1~12 입력 시
#   지정한 수량만큼 영문 Wikipedia에서 직접 수집해 봅니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 49단계: 다중 문서 포맷을 지원하는 카테고리 웹 RAG "
    "챗봇을 완성했음"
)
print(
    "[이번 단계] 51단계: 단일 파일로 위키 수량 수집 + "
    "한국어→영문 교차언어 검색 체험"
)
print(
    "[다음 단계] 52단계: Wine Wiki 수집·색인·출처 표기를 갖춘 대화형 "
    "웹 RAG 챗봇"
)
print("=" * 60)

SNAPSHOT_PATH = Path("data/wine_wiki_articles.json")
DEMO_SAVE_PATH = Path("outputs/wine_wiki_base_sample.json")
WIKI_TOPICS = [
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
# Wikimedia API는 식별 가능한 User-Agent 헤더가 없으면 403
# Forbidden으로 차단합니다.
WIKI_HEADERS = {
    "User-Agent": (
        "27RAGCurriculumBot/1.0 "
        "(https://github.com/example/27_RAG) requests"
    )
}

raw_n = input(
    f"\n1) 수집할 문서 수 입력 (0 또는 Enter=기존 스냅샷, "
    f"1~{len(WIKI_TOPICS)}=직접 수집): "
).strip()

if not raw_n or raw_n == "0":
    if SNAPSHOT_PATH.exists():
        raw_json = SNAPSHOT_PATH.read_text(encoding="utf-8")
        articles = json.loads(raw_json)
        print(
            f"   -> 기존 스냅샷 재사용: {SNAPSHOT_PATH} "
            f"({len(articles)}개 문서)"
        )
    else:
        print("   -> 기존 스냅샷이 없어 기본 3개 주제를 수집합니다.")
        raw_n = "3"

if raw_n and raw_n != "0":
    try:
        count = max(1, min(int(raw_n), len(WIKI_TOPICS)))
    except ValueError:
        print("   -> 숫자가 아니므로 기본 3개 주제만 수집합니다.")
        count = 3
    selected = WIKI_TOPICS[:count]
    print(f"   -> 영문 Wikipedia에서 {count}개 주제 수집 중...")
    articles = []
    for title_q in selected:
        # [새 개념 1] Wikipedia MediaWiki API HTTP 요청
        # - requests.get()으로 외부 웹 API에 질의를 보냅니다.
        #   explaintext="1": HTML 태그 없이 순수 본문 텍스트만 요청합니다.
        #   redirects="1": 넘겨주기(리다이렉트) 문서도 자동으로 따라갑니다.
        resp = requests.get(
            "https://en.wikipedia.org/w/api.php",
            headers=WIKI_HEADERS,
            params={
                "action": "query",
                "format": "json",
                "prop": "extracts",
                "explaintext": "1",
                "redirects": "1",
                "titles": title_q,
            },
            timeout=15,
        )
        # raise_for_status(): 4xx/5xx HTTP 오류 응답 시 즉시 예외를 내어
        # 잘못된 JSON 파싱을 막습니다.
        resp.raise_for_status()
        pages = resp.json().get("query", {}).get("pages", {}).values()
        for p in pages:
            ext = p.get("extract", "").strip()
            if not ext:
                continue
            title = p["title"]
            articles.append(
                {
                    "title": title,
                    "extract": ext,
                    "url": (
                        "https://en.wikipedia.org/wiki/"
                        + title.replace(" ", "_")
                    ),
                }
            )
    DEMO_SAVE_PATH.parent.mkdir(parents=True, exist_ok=True)
    DEMO_SAVE_PATH.write_text(
        json.dumps(articles, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(
        f"   -> 저장 완료: {DEMO_SAVE_PATH} ({len(articles)}개 문서)"
    )

docs = [
    Document(
        page_content=(a.get("extract") or a.get("text", ""))[:1500],
        metadata={"title": a["title"], "url": a.get("url", "")},
    )
    for a in articles
]

# 2. 다국어 임베딩(BAAI/bge-m3) + 인메모리 Chroma 색인
print(
    "\n2) 다국어 임베딩(BAAI/bge-m3)으로 영문 문서를 인메모리 "
    "Chroma에 색인 중..."
)
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    encode_kwargs={"normalize_embeddings": True},
)
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory=None,
)

# 3. 한국어 질문으로 영문 문서 교차언어 검색
default_query = "스테이크와 어울리는 레드 와인을 추천해 주세요"
query = (
    input(
        "\n3) 한국어 질문을 입력하세요 (Enter 시 기본 질문): "
    ).strip()
    or default_query
)
results = vectorstore.similarity_search(query, k=2)

print("\n[한국어 질문에 대한 영문 위키 검색 결과 Top 2]")
for idx, doc in enumerate(results, start=1):
    preview = doc.page_content[:180].replace("\n", " ")
    print(f"  {idx}. [{doc.metadata.get('title')}] {preview}...")
