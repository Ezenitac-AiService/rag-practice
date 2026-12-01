"""Reusable RAG helper functions for Lessons 6-8."""

from pathlib import Path
import pandas as pd
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)


def validate_file_exists(file_path: str | Path) -> Path:
    """Verify that a required dataset file exists, raising a clear Korean error otherwise."""
    # Path 객체로 변환하면 운영체제(Windows/Linux/macOS)에 상관없이 경로를 안전하게 다룰 수 있습니다.
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(
            f"필요한 데이터 파일을 찾을 수 없습니다: '{path}'. "
            "프로젝트 폴더에 파일이 존재하는지 확인해 주세요."
        )
    return path


def filter_non_empty_chunks(documents: list[Document]) -> list[Document]:
    """Remove whitespace-only chunks while preserving original Document metadata."""
    # list[Document]: LangChain의 문서 조각(Document)들이 여러 개 담긴 리스트라는 뜻의 타입 힌트입니다.
    # 공백이나 줄바꿈만 남은 빈 청크는 검색 품질을 떨어뜨리므로 걸러내고, 원본 메타데이터(페이지 번호 등)는 유지합니다.
    return [doc for doc in documents if doc.page_content and doc.page_content.strip()]


def split_markdown_with_headers(
    markdown_text: str,
    *,
    chunk_size: int = 700,
    chunk_overlap: int = 50,
) -> list[Document]:
    """Split Markdown by heading structure first, then apply size-bounded chunking."""
    if not markdown_text or not markdown_text.strip():
        return []

    # 1단계: MarkdownHeaderTextSplitter를 사용해 마크다운 제목(#, ##, ###) 단위로 먼저 나눕니다.
    # 이렇게 하면 각 청크의 metadata에 {"h1": "1장...", "h2": "1.1..."} 형태로 제목 맥락이 함께 저장됩니다.
    headers_to_split_on = [
        ("#", "h1"),
        ("##", "h2"),
        ("###", "h3"),
    ]
    header_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
    header_docs = header_splitter.split_text(markdown_text)

    # 2단계: 한 제목 아래 본문이 너무 길어 LLM 입력 한도를 넘기지 않도록 글자 수 기준으로 한 번 더 나눕니다.
    size_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    split_docs = size_splitter.split_documents(header_docs)
    return filter_non_empty_chunks(split_docs)


def format_car_price_rows(df: pd.DataFrame) -> list[str]:
    """Convert tabular car-price rows into natural-language Korean sentences."""
    if df.empty:
        raise ValueError("엑셀 데이터가 비어 있습니다. 최소 1건 이상의 차량 데이터가 필요합니다.")

    # 엑셀 표에 꼭 있어야 하는 열(컬럼) 이름이 빠지지 않았는지 먼저 검사합니다.
    required_cols = {"제조사", "모델", "가격(만원)"}
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(f"엑셀 파일에 필요한 열이 없습니다: {sorted(missing)}")

    # 표의 각 행(row)을 임베딩 모델이 의미를 잘 이해할 수 있는 자연스러운 한국어 문장으로 바꿉니다.
    return [
        f"{row['제조사']} {row['모델']} 가격은 {row['가격(만원)']}만원입니다."
        for _, row in df.iterrows()
    ]


def format_docs_for_context(docs: list[Document]) -> str:
    """Join retrieved Document chunks into a single prompt context string."""
    # 검색된 여러 문서 조각을 빈 줄(\n\n)로 구분해 하나의 긴 문맥 문자열로 합칩니다.
    return "\n\n".join(doc.page_content for doc in docs if doc.page_content.strip())


def build_rag_prompt_template(domain_hint: str = "주어진 문맥(Context)") -> ChatPromptTemplate:
    """Create a grounded Korean RAG prompt template that refuses out-of-scope queries."""
    # 환각(Hallucination: AI가 모르는 내용을 사실처럼 지어내는 현상)을 막기 위해
    # 문맥에 없는 내용은 반드시 "모른다"고 답하도록 프롬프트에 명확한 규칙을 적습니다.
    template = f"""{domain_hint}만을 바탕으로 질문에 한국어로 정중하고 정확하게 답하세요.
문맥에 없는 내용은 절대 지어내지 말고, 정보가 없으면 "주어진 문서에서 해당 정보를 찾을 수 없어 모른다"고 답변하세요.

문맥:
{{context}}

질문: {{question}}

답변:"""
    return ChatPromptTemplate.from_template(template)
