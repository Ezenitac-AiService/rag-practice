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
