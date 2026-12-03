"""Two-tier RAG Triad retrieval, context assembly, cassette replay, and live LLM tests."""

from __future__ import annotations

import json
import math
import os
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

import pandas as pd
import pytest
from langchain_chroma import Chroma
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

from rag_helpers.category_store import CategoryVectorStore
from rag_helpers.llm_provider import invoke_with_fallback
from rag_helpers.rag_eval import (
    hit_rate_at_k,
    recall_at_k,
    verify_groundedness,
    verify_out_of_scope_refusal,
)
from rag_helpers.rag_utils import (
    build_rag_prompt_template,
    format_car_price_rows,
    format_docs_for_context,
    split_markdown_with_headers,
)
from rag_helpers.wine_wiki import articles_to_documents, load_wine_wiki_snapshot

ROOT_DIR = Path(__file__).resolve().parent.parent
CASSETTE_PATH = ROOT_DIR / "tests" / "fixtures" / "rag_grounding_cassettes.json"


def _cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


def _available_ollama_model() -> str | None:
    try:
        with urlopen("http://127.0.0.1:11434/api/tags", timeout=1.5) as resp:
            if resp.status != 200:
                return None
            payload = json.loads(resp.read().decode("utf-8"))
            names = [m["name"] for m in payload.get("models", []) if "bge-m3" not in m.get("name", "")]
            return names[0] if names else None
    except (URLError, OSError, json.JSONDecodeError, KeyError):
        return None


@pytest.fixture(scope="module")
def bge_m3_embeddings() -> HuggingFaceEmbeddings:
    """Load real BAAI/bge-m3 embeddings once per module for fast offline retrieval tests."""
    return HuggingFaceEmbeddings(
        model_name="BAAI/bge-m3",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


# ---------------------------------------------------------------------------
# US1: Real BAAI/bge-m3 Retrieval Quality across 4 Curriculum Domains
# ---------------------------------------------------------------------------


def test_bge_m3_cosine_similarity_ranking(bge_m3_embeddings: HuggingFaceEmbeddings) -> None:
    """14번 기초: 의미가 가까운 문장의 코사인 유사도가 무관한 문장보다 높아야 한다."""
    query_vec = bge_m3_embeddings.embed_query("달콤한 과일 추천")
    fruit_vec = bge_m3_embeddings.embed_query("사과와 바나나는 달콤한 과일입니다.")
    traffic_vec = bge_m3_embeddings.embed_query("오늘 서울의 자동차 교통량이 많습니다.")

    fruit_sim = _cosine_similarity(query_vec, fruit_vec)
    traffic_sim = _cosine_similarity(query_vec, traffic_vec)
    assert fruit_sim > traffic_sim + 0.1


def test_tabular_car_prices_retrieval_metrics(bge_m3_embeddings: HuggingFaceEmbeddings) -> None:
    """21번 도메인: car_prices.xlsx 표 데이터에서 도요타 RAV4 행을 빠짐없이 검색한다."""
    df = pd.read_excel(ROOT_DIR / "car_prices.xlsx")
    sentences = format_car_price_rows(df)
    docs = [
        Document(
            page_content=sentence,
            metadata={"row_id": f"row_{idx}", "brand": str(row["제조사"]), "model": str(row["모델"])},
        )
        for idx, (sentence, (_, row)) in enumerate(zip(sentences, df.iterrows()))
    ]
    relevant_ids = [
        doc.metadata["row_id"]
        for doc in docs
        if doc.metadata["brand"] == "도요타" and doc.metadata["model"] == "RAV4"
    ]
    assert len(relevant_ids) >= 2

    vectorstore = FAISS.from_documents(docs, bge_m3_embeddings)
    retrieved = vectorstore.similarity_search("도요타 RAV4 가격", k=4)
    retrieved_ids = [doc.metadata["row_id"] for doc in retrieved]

    assert hit_rate_at_k(retrieved_ids, relevant_ids, k=4) == 1.0
    assert recall_at_k(retrieved_ids, relevant_ids, k=4) >= 0.8


def test_uploaded_docs_retrieval_metrics(
    bge_m3_embeddings: HuggingFaceEmbeddings, tmp_path: Path
) -> None:
    """43~44번 도메인: sample.md와 sample.txt가 함께 있을 때 질문에 맞는 문서를 검색한다."""
    md_text = (ROOT_DIR / "data" / "samples" / "sample.md").read_text(encoding="utf-8")
    txt_text = (ROOT_DIR / "data" / "samples" / "sample.txt").read_text(encoding="utf-8")

    md_chunks = split_markdown_with_headers(md_text)
    for chunk in md_chunks:
        chunk.metadata["source"] = "sample.md"
    txt_doc = Document(page_content=txt_text, metadata={"source": "sample.txt"})

    vectorstore = Chroma.from_documents(
        documents=[*md_chunks, txt_doc],
        embedding=bge_m3_embeddings,
        collection_name="uploaded_docs_eval",
        persist_directory=str(tmp_path / "chroma_uploaded"),
    )
    retrieved = vectorstore.similarity_search("카베르네 소비뇽 스테이크 어울리는 음식", k=2)
    retrieved_sources = [str(doc.metadata.get("source", "")) for doc in retrieved]

    assert hit_rate_at_k(retrieved_sources, ["sample.md"], k=2) == 1.0
    assert recall_at_k(retrieved_sources, ["sample.md"], k=2) >= 0.8


def test_category_isolated_retrieval_and_negative_scoping(
    bge_m3_embeddings: HuggingFaceEmbeddings, tmp_path: Path
) -> None:
    """12~13/18번 도메인: 카테고리 격리 검색 시 타 카테고리 문서가 유출되지 않아야 한다."""
    store = CategoryVectorStore(tmp_path / "category_db", bge_m3_embeddings)
    md_text = (ROOT_DIR / "data" / "samples" / "sample.md").read_text(encoding="utf-8")
    txt_text = (ROOT_DIR / "data" / "samples" / "sample.txt").read_text(encoding="utf-8")

    md_chunks = split_markdown_with_headers(md_text)
    for chunk in md_chunks:
        chunk.metadata["source"] = "sample.md"
    store.upsert_document_chunks("와인", "sample.md", md_chunks)
    store.upsert_document_chunks(
        "실습안내", "sample.txt", [Document(page_content=txt_text, metadata={"source": "sample.txt"})]
    )

    wine_hits = store.query_category("와인", "카베르네 소비뇽 스테이크", k=2)
    wine_sources = [str(doc.metadata.get("source", "")) for doc in wine_hits]
    assert hit_rate_at_k(wine_sources, ["sample.md"], k=2) == 1.0
    assert recall_at_k(wine_sources, ["sample.md"], k=2) >= 0.8
    assert all(doc.metadata.get("category") == "와인" for doc in wine_hits)

    # 부정 스코핑 검증: '와인' 카테고리에서 '실습안내' 키워드를 검색해도 sample.txt가 나오면 안 됨
    cross_query_in_wine = store.query_category("와인", "임베딩 벡터 데이터베이스 한국어 TTS", k=2)
    assert all(doc.metadata.get("source") != "sample.txt" for doc in cross_query_in_wine)
    assert all(doc.metadata.get("category") == "와인" for doc in cross_query_in_wine)

    cross_query_in_guide = store.query_category("실습안내", "카베르네 소비뇽 스테이크", k=2)
    assert all(doc.metadata.get("source") != "sample.md" for doc in cross_query_in_guide)
    assert all(doc.metadata.get("category") == "실습안내" for doc in cross_query_in_guide)


def test_cross_lingual_wine_wiki_retrieval_metrics(
    bge_m3_embeddings: HuggingFaceEmbeddings,
) -> None:
    """52번 도메인: 한국어 질문으로 영문 위키 스냅샷(wine_wiki_articles.json)에서 관련 문서를 찾는다."""
    articles = load_wine_wiki_snapshot(ROOT_DIR / "data" / "wine_wiki_articles.json")
    all_docs = articles_to_documents(articles)

    # 테스트 속도와 재현성을 위해 12개 문서 각각의 앞부분 최대 3개 청크(총 ~36개)로 인덱스를 구성합니다.
    per_source_counts: dict[str, int] = {}
    sampled_docs: list[Document] = []
    for doc in all_docs:
        src = str(doc.metadata.get("source", ""))
        count = per_source_counts.get(src, 0)
        if count < 3:
            sampled_docs.append(doc)
            per_source_counts[src] = count + 1

    vectorstore = FAISS.from_documents(sampled_docs, bge_m3_embeddings)
    retrieved = vectorstore.similarity_search("스테이크와 어울리는 카베르네 소비뇽 레드 와인", k=4)
    retrieved_sources = [str(doc.metadata.get("source", "")) for doc in retrieved]

    relevant_sources = ["Cabernet Sauvignon", "Wine and food pairing"]
    assert hit_rate_at_k(retrieved_sources, relevant_sources, k=4) == 1.0
    assert recall_at_k(retrieved_sources, relevant_sources, k=4) >= 0.8


# ---------------------------------------------------------------------------
# US2: Context Assembly & Recorded Cassette Groundedness Replay
# ---------------------------------------------------------------------------


def test_context_assembly_and_prompt_formatting() -> None:
    """컨텍스트 직렬화와 프롬프트 템플릿이 근거 제한 지침을 보존하는지 확인한다."""
    docs = [
        Document(page_content="제조사: 도요타 | 모델: RAV4 | 가격(만원): 4086000"),
        Document(page_content="제조사: 도요타 | 모델: RAV4 | 가격(만원): 6792000"),
    ]
    context = format_docs_for_context(docs)
    assert "4086000" in context
    assert "6792000" in context

    prompt = build_rag_prompt_template()
    formatted = prompt.format(context=context, question="도요타 RAV4 가격은?")
    assert "4086000" in formatted
    assert "도요타 RAV4 가격은?" in formatted
    assert "문맥(Context)" in formatted


def test_recorded_cassettes_pass_rag_triad_groundedness() -> None:
    """저장된 실제 응답 카세트가 RAG Triad 근거성/무응답 거절 게이트를 통과해야 한다."""
    payload = json.loads(CASSETTE_PATH.read_text(encoding="utf-8"))
    cases = payload["cases"]
    assert len(cases) >= 4

    for case in cases:
        if case["is_refusal"]:
            result = verify_out_of_scope_refusal(case["context_excerpt"], case["answer"])
        else:
            result = verify_groundedness(
                case["context_excerpt"],
                case["answer"],
                case["required_facts"],
                upgrade_hint=case.get("upgrade_hint", ""),
            )
        assert result.passed is True, f"[{case['id']}] {result.diagnosis}"


def test_hallucinated_answer_fails_groundedness_with_korean_diagnosis() -> None:
    """컨텍스트에 없는 사실이 누락되거나 왜곡된 답변은 근거성 실패와 한국어 진단을 반환한다."""
    context = "제조사: 도요타 | 모델: RAV4 | 가격(만원): 4086000"
    hallucinated_answer = "도요타 RAV4의 가격은 9999999만원입니다."
    result = verify_groundedness(
        context,
        hallucinated_answer,
        ["RAV4", "4086000"],
        upgrade_hint="54번 메타데이터 필터링 단계를 확인하세요.",
    )
    assert result.passed is False
    assert result.failed_leg == "Groundedness"
    assert "문맥에는 근거가 있으나" in result.diagnosis
    assert "4086000" in result.missing_from_answer
    assert "54번" in result.diagnosis


# ---------------------------------------------------------------------------
# US3: Live End-to-End RAG Groundedness & Refusal (Opt-in @pytest.mark.live_llm)
# ---------------------------------------------------------------------------


@pytest.mark.live_llm
def test_live_llm_end_to_end_groundedness_and_refusal(
    bge_m3_embeddings: HuggingFaceEmbeddings,
) -> None:
    """실제 Groq 또는 로컬 Ollama 호출로 검색->프롬프트->답변->근거성/거절 전체 경로를 검증한다."""
    from dotenv import load_dotenv

    load_dotenv()
    groq_api_key = os.getenv("GROQ_API_KEY", "").strip() or None
    ollama_model = _available_ollama_model()
    if not groq_api_key and not ollama_model:
        pytest.skip("GROQ_API_KEY가 없고 로컬 Ollama 모델도 없어 live_llm 테스트를 건너뜁니다.")

    df = pd.read_excel(ROOT_DIR / "car_prices.xlsx")
    docs = [Document(page_content=row_text) for row_text in format_car_price_rows(df)]
    vectorstore = FAISS.from_documents(docs, bge_m3_embeddings)

    # 1) 근거 기반 질의 검증
    in_scope_query = "도요타 RAV4의 가격은 몇 만원인가요? 등록된 가격을 모두 알려주세요."
    retrieved = vectorstore.similarity_search(in_scope_query, k=4)
    context_text = format_docs_for_context(retrieved)
    prompt = build_rag_prompt_template()
    prompt_value = prompt.format_messages(context=context_text, question=in_scope_query)

    in_scope_res = invoke_with_fallback(
        prompt_value,
        temperature=0.0,
        groq_api_key=groq_api_key,
        ollama_model=ollama_model or "gemma4:e4b",
    )
    grounded_check = verify_groundedness(
        context_text,
        in_scope_res.content,
        ["RAV4", "4086000"],
        upgrade_hint="실시간 LLM 응답에 검색된 숫자 근거가 누락되었습니다.",
    )
    assert grounded_check.passed is True, grounded_check.diagnosis

    # 2) 범위 밖 질의 무응답/거절 검증
    oos_query = "화성 탐사선 퍼서비어런스의 발사 비용은 얼마인가요?"
    oos_prompt_value = prompt.format_messages(context=context_text, question=oos_query)
    oos_res = invoke_with_fallback(
        oos_prompt_value,
        temperature=0.0,
        groq_api_key=groq_api_key,
        ollama_model=ollama_model or "gemma4:e4b",
    )
    refusal_check = verify_out_of_scope_refusal(context_text, oos_res.content)
    assert refusal_check.passed is True, refusal_check.diagnosis
