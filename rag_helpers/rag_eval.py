"""RAG Triad (Context Relevance, Groundedness, Answer Relevance) and retrieval metrics helpers."""

from dataclasses import dataclass, field
import re


def _normalize_for_fact_match(text: str) -> str:
    """Normalize case and strip numeric thousand-separator commas for fact matching."""
    return re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", text).casefold()


DEFAULT_REFUSAL_MARKERS: tuple[str, ...] = (
    "모른다",
    "찾을 수 없",
    "포함되어 있지 않",
    "정보가 없",
    "확인할 수 없",
    "알 수 없",
)


@dataclass(frozen=True)
class GroundingCheckResult:
    """Diagnostic result from evaluating a RAG response against retrieved context."""

    passed: bool
    failed_leg: str | None = None
    diagnosis: str = ""
    missing_from_context: list[str] = field(default_factory=list)
    missing_from_answer: list[str] = field(default_factory=list)


def hit_rate_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float:
    """Compute Hit Rate@k (1.0 if at least one relevant item is in top-k, else 0.0)."""
    # k가 0 이하이거나 정답 목록이 비어 있으면 맞힌 문서가 없으므로 0.0을 반환합니다.
    if k <= 0 or not relevant_ids:
        return 0.0
    # 상위 k개 검색 결과 중 정답 문서 ID가 하나라도 포함되어 있는지 검사합니다.
    relevant_set = set(relevant_ids)
    return 1.0 if any(doc_id in relevant_set for doc_id in retrieved_ids[:k]) else 0.0


def recall_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float:
    """Compute Recall@k (fraction of unique relevant items found in top-k)."""
    if k <= 0 or not relevant_ids:
        return 0.0
    # 전체 정답 문서 집합 중 상위 k개 검색 결과에서 찾아낸 비율(0.0 ~ 1.0)을 계산합니다.
    relevant_set = set(relevant_ids)
    found_count = len(set(retrieved_ids[:k]) & relevant_set)
    return found_count / len(relevant_set)


def verify_groundedness(
    context_text: str,
    answer_text: str,
    required_facts: list[str],
    *,
    upgrade_hint: str = "",
    refusal_markers: tuple[str, ...] = DEFAULT_REFUSAL_MARKERS,
) -> GroundingCheckResult:
    """Verify RAG Triad legs: Context Relevance -> Answer Relevance -> Groundedness."""
    norm_context = _normalize_for_fact_match(context_text)
    norm_answer = _normalize_for_fact_match(answer_text)

    # 1축(Context Relevance): 검색으로 모아 온 문맥 안에 정답 근거 사실이 실제로 들어 있는지 먼저 확인합니다.
    missing_ctx = [fact for fact in required_facts if _normalize_for_fact_match(fact) not in norm_context]
    if missing_ctx:
        hint_suffix = f" [개선 안내] {upgrade_hint}" if upgrade_hint else ""
        return GroundingCheckResult(
            passed=False,
            failed_leg="Context Relevance",
            diagnosis=(
                f"검색된 문맥(Context)에 핵심 근거 {missing_ctx}가 없습니다.{hint_suffix}"
            ),
            missing_from_context=missing_ctx,
        )

    # 3축(Answer Relevance): 문맥에 답이 있는데도 빈 답변이거나 잘못 거절("모른다")했는지 확인합니다.
    if not answer_text.strip() or any(marker in answer_text for marker in refusal_markers):
        return GroundingCheckResult(
            passed=False,
            failed_leg="Answer Relevance",
            diagnosis="문맥에 근거가 존재하지만 답변이 비어 있거나 잘못 거절했습니다.",
            missing_from_answer=list(required_facts),
        )

    # 2축(Groundedness / Faithfulness): 문맥에 있던 핵심 사실이 실제 LLM 답변에 반영되었는지 확인합니다.
    missing_ans = [fact for fact in required_facts if _normalize_for_fact_match(fact) not in norm_answer]
    if missing_ans:
        hint_suffix = f" [개선 안내] {upgrade_hint}" if upgrade_hint else ""
        return GroundingCheckResult(
            passed=False,
            failed_leg="Groundedness",
            diagnosis=(
                f"문맥에는 근거가 있으나 생성된 답변에 {missing_ans}가 반영되지 않았습니다.{hint_suffix}"
            ),
            missing_from_answer=missing_ans,
        )

    return GroundingCheckResult(
        passed=True,
        diagnosis="RAG Triad 3축(Context Relevance, Answer Relevance, Groundedness) 모두 통과",
    )


def verify_out_of_scope_refusal(
    context_text: str,
    answer_text: str,
    *,
    refusal_markers: tuple[str, ...] = DEFAULT_REFUSAL_MARKERS,
) -> GroundingCheckResult:
    """Verify that out-of-scope queries trigger an explicit refusal rather than hallucination."""
    # 문맥에 없는 질문을 던졌을 때, AI가 그럴듯하게 지어내지 않고 거절 문구를 출력했는지 검사합니다.
    if any(marker in answer_text for marker in refusal_markers):
        return GroundingCheckResult(
            passed=True,
            diagnosis="범위 밖 질문에 대해 환각 없이 안전하게 거절함",
        )
    return GroundingCheckResult(
        passed=False,
        failed_leg="Groundedness",
        diagnosis=(
            "문맥에 근거가 없는 범위 밖 질문임에도 거절 문구 없이 답변을 생성했습니다(환각 위험)."
        ),
    )
