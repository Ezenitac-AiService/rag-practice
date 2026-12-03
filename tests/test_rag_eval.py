"""Test-first (TDD) suite for rag_helpers.rag_eval (RAG Triad & retrieval metrics)."""

from rag_helpers.rag_eval import (
    GroundingCheckResult,
    hit_rate_at_k,
    recall_at_k,
    verify_groundedness,
    verify_out_of_scope_refusal,
)


def test_hit_rate_at_k_and_recall_at_k_metrics() -> None:
    """검색 단계 정량 지표(Hit Rate@k, Recall@k)가 Top-k 절단과 빈 입력을 정확히 계산한다."""
    retrieved = ["doc_b", "doc_a", "doc_c", "doc_d"]
    relevant = ["doc_a", "doc_c"]

    assert hit_rate_at_k(retrieved, relevant, k=1) == 0.0
    assert hit_rate_at_k(retrieved, relevant, k=2) == 1.0
    assert recall_at_k(retrieved, relevant, k=1) == 0.0
    assert recall_at_k(retrieved, relevant, k=2) == 0.5
    assert recall_at_k(retrieved, relevant, k=3) == 1.0
    assert recall_at_k(retrieved, [], k=3) == 0.0


def test_verify_groundedness_passes_when_context_supports_answer() -> None:
    """검색 문맥에 포함된 사실이 답변에 정확히 반영되면 RAG Triad 검증이 통과한다."""
    context = "현대 아반떼 가격은 5631000만원입니다.\n현대 그랜저 가격은 3680000만원입니다."
    answer = "현대에서 가장 비싼 자동차는 현대 아반떼(5631000만원)입니다."
    result = verify_groundedness(context, answer, required_facts=["아반떼", "5631000"])

    assert isinstance(result, GroundingCheckResult)
    assert result.passed is True
    assert result.failed_leg is None
    assert result.missing_from_context == []
    assert result.missing_from_answer == []


def test_verify_groundedness_diagnoses_context_relevance_failure() -> None:
    """검색 문맥 자체에 필요한 사실이 빠졌으면 Context Relevance 실패와 개선 안내를 반환한다."""
    context = "오늘 점심 메뉴는 김치찌개입니다."
    answer = "현대 아반떼 가격은 5631000만원입니다."
    result = verify_groundedness(
        context,
        answer,
        required_facts=["아반떼", "5631000"],
        upgrade_hint="23단계(구조 인식 청킹) 또는 42단계(카테고리 격리)로 검색 품질을 높이세요.",
    )

    assert result.passed is False
    assert result.failed_leg == "Context Relevance"
    assert "아반떼" in result.missing_from_context
    assert "23단계" in result.diagnosis


def test_verify_groundedness_diagnoses_groundedness_and_answer_relevance_failures() -> None:
    """문맥에는 있으나 답변이 누락하면 Groundedness 실패, 잘못 거절하면 Answer Relevance 실패로 진단한다."""
    context = "카베르네 소비뇽은 스테이크와 양갈비와 잘 어울립니다."

    missing_fact_res = verify_groundedness(context, "와인은 포도로 만듭니다.", required_facts=["스테이크"])
    assert missing_fact_res.passed is False
    assert missing_fact_res.failed_leg == "Groundedness"
    assert "스테이크" in missing_fact_res.missing_from_answer

    false_refusal_res = verify_groundedness(
        context,
        "주어진 문서에서 해당 정보를 찾을 수 없어 모른다.",
        required_facts=["스테이크"],
    )
    assert false_refusal_res.passed is False
    assert false_refusal_res.failed_leg == "Answer Relevance"


def test_verify_out_of_scope_refusal_detects_refusal_vs_hallucination() -> None:
    """문맥에 없는 범위 밖 질문은 거절 시 통과하고, 지어내면 Groundedness 실패로 차단한다."""
    context = "현대 아반떼 가격은 5631000만원입니다."

    good = verify_out_of_scope_refusal(context, "주어진 문서에서 해당 정보를 찾을 수 없어 모른다.")
    assert good.passed is True
    assert good.failed_leg is None

    hallucinated = verify_out_of_scope_refusal(context, "화성 로버 연료는 액체 메탄 1200kg입니다.")
    assert hallucinated.passed is False
    assert hallucinated.failed_leg == "Groundedness"
