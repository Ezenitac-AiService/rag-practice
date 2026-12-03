"""Test-first (TDD) suite for rag_helpers.rag_utils using real local inputs."""

from pathlib import Path
import pandas as pd
import pytest
from langchain_core.documents import Document

from rag_helpers.rag_utils import (
    build_rag_prompt_template,
    filter_non_empty_chunks,
    format_car_price_rows,
    format_docs_for_context,
    split_markdown_with_headers,
    validate_file_exists,
)


def test_filter_non_empty_chunks_removes_whitespace_and_keeps_metadata() -> None:
    docs = [
        Document(page_content="   \n\t ", metadata={"page": 1}),
        Document(page_content="유효한 문서 본문입니다.", metadata={"page": 2, "source": "guide.pdf"}),
    ]
    filtered = filter_non_empty_chunks(docs)
    assert len(filtered) == 1
    assert filtered[0].page_content == "유효한 문서 본문입니다."
    assert filtered[0].metadata == {"page": 2, "source": "guide.pdf"}


def test_split_markdown_with_headers_preserves_header_metadata() -> None:
    sample_md = (
        "# 1장 UI 원칙\n"
        "사용자는 일관된 메뉴 구조를 기대합니다.\n\n"
        "## 1.1 내비게이션\n"
        "현재 위치를 명확히 표시해야 합니다.\n"
    )
    chunks = split_markdown_with_headers(sample_md, chunk_size=200, chunk_overlap=20)
    assert len(chunks) >= 2
    assert any("1장 UI 원칙" in c.metadata.get("h1", "") for c in chunks)
    assert all(c.page_content.strip() for c in chunks)


def test_format_car_price_rows_from_real_dataframe() -> None:
    df = pd.DataFrame(
        [
            {"제조사": "현대", "모델": "아반떼", "가격(만원)": 2200},
            {"제조사": "기아", "모델": "쏘렌토", "가격(만원)": 3800},
        ]
    )
    texts = format_car_price_rows(df)
    assert texts == [
        "현대 아반떼 가격은 2200만원입니다.",
        "기아 쏘렌토 가격은 3800만원입니다.",
    ]


def test_format_car_price_rows_raises_on_empty_dataframe() -> None:
    with pytest.raises(ValueError, match="비어"):
        format_car_price_rows(pd.DataFrame())


def test_format_docs_for_context_joins_cleanly() -> None:
    docs = [Document(page_content="첫 번째 문맥"), Document(page_content="두 번째 문맥")]
    assert format_docs_for_context(docs) == "첫 번째 문맥\n\n두 번째 문맥"


def test_validate_file_exists_raises_korean_error_for_missing_path(tmp_path: Path) -> None:
    missing = tmp_path / "missing.pdf"
    with pytest.raises(FileNotFoundError, match="찾을 수 없습니다"):
        validate_file_exists(missing)


def test_build_rag_prompt_template_includes_grounding_instruction() -> None:
    prompt = build_rag_prompt_template()
    rendered = prompt.format(context="아반떼 가격은 2200만원입니다.", question="화성 탐사선 가격은?")
    assert "모른다" in rendered or "없" in rendered
    assert "화성 탐사선 가격은?" in rendered


def test_build_wine_pairing_prompt_template_allows_culinary_reasoning():
    """Wine pairing prompt must apply retrieved pairing principles without refusing dishes."""
    from rag_helpers.rag_utils import build_wine_pairing_prompt_template

    prompt = build_wine_pairing_prompt_template()
    rendered = prompt.format(context="Champagne pairs well with fried food.", question="파전과 가격")
    assert "페어링" in rendered or "원칙" in rendered
    assert "주어진 문서에서 해당 정보를 찾을 수 없어 모른다" not in rendered


def test_select_sample_metadata_chunk_skips_empty_leading_metadata() -> None:
    """선행 청크 메타데이터가 비어 있어도 실제 제목 메타데이터가 있는 청크를 선택한다."""
    from rag_helpers.rag_utils import select_sample_metadata_chunk

    # 표지(0번)처럼 제목이 없어 metadata가 {}인 청크가 앞에 와도,
    # 실제로 제목 메타데이터(h2)가 채워진 1번 청크를 대표 샘플로 골라야 합니다.
    chunks = [
        Document(page_content="표지", metadata={}),
        Document(page_content="본문", metadata={"h2": "1. 기본 원칙"}),
        Document(page_content="세부", metadata={"h2": "1. 기본 원칙", "h3": "가독성"}),
    ]
    idx, chosen = select_sample_metadata_chunk(chunks)
    assert idx == 1
    assert chosen.metadata == {"h2": "1. 기본 원칙"}


def test_select_sample_metadata_chunk_falls_back_when_all_empty() -> None:
    """모든 청크의 메타데이터가 비어 있으면 첫 번째 청크로 안전하게 폴백한다."""
    from rag_helpers.rag_utils import select_sample_metadata_chunk

    # 제목(#, ##)이 전혀 없는 문서라도 오류를 내지 않고 0번 청크를 반환해야 합니다.
    chunks = [Document(page_content="일반 본문", metadata={})]
    idx, chosen = select_sample_metadata_chunk(chunks)
    assert idx == 0
    assert chosen.metadata == {}


def test_find_first_table_page_index_detects_markdown_table_and_handles_missing() -> None:
    """마크다운 표가 포함된 첫 페이지 인덱스를 찾고, 표가 없으면 None을 반환한다."""
    from rag_helpers.rag_utils import find_first_table_page_index

    # 표지(0), 일반 본문(1), 마크다운 표가 들어 있는 페이지(2) 중 2번 인덱스를 찾아야 합니다.
    pages = [
        "# 표지\n전자정부 가이드라인",
        "## 본문\n일반 문단입니다.",
        "## 설계 기준\n| 항목 | 설명 |\n| --- | --- |\n| 명도 | 4.5:1 이상 |",
    ]
    assert find_first_table_page_index(pages) == 2
    # 표 구분선(|---|)이 없는 페이지들만 있으면 None을 반환하는지 확인합니다.
    assert find_first_table_page_index(["# 제목만 있음", "표가 없는 일반 페이지"]) is None


def test_format_comparison_excerpt_focuses_table_and_bounds_output() -> None:
    """표 영역을 우선 발췌하고 최대 줄 수(10줄)·글자 수(400자) 초과 시 생략(...) 표시를 붙인다."""
    from rag_helpers.rag_utils import format_comparison_excerpt

    # 앞부분에 긴 서론이 있더라도 prefer_table=True이면 표 시작 줄부터 잘라 보여 주고,
    # 10줄·400자를 넘기면 터미널 가독성을 위해 "..."으로 깔끔히 줄여야 합니다.
    long_prefix = "\n".join(f"서론 문장 {i}" for i in range(1, 15))
    table_block = (
        "| 원칙 | 설명 |\n"
        "| --- | --- |\n"
        "| 1 | 사용자 중심 |\n"
        "| 2 | 모두를 위한 설계 |"
    )
    text = f"{long_prefix}\n{table_block}\n" + "\n".join(f"후속 문장 {i} " + ("가나다라" * 20) for i in range(10))

    excerpt = format_comparison_excerpt(text, max_lines=10, max_chars=400, prefer_table=True)
    assert "| 원칙 | 설명 |" in excerpt
    assert len(excerpt.splitlines()) <= 10
    assert len(excerpt) <= 404  # "..." 포함 여유
    assert excerpt.endswith("...")
