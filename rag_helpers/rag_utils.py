"""Reusable RAG helper functions for Lessons 6-8."""

from pathlib import Path
import re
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


def build_wine_pairing_prompt_template() -> ChatPromptTemplate:
    """Create a Korean sommelier RAG prompt that applies retrieved pairing principles."""
    # 영문 위키에는 한국 음식(예: 파전, 봉골레 스파게티) 이름이 직접 없을 수 있으므로,
    # 검색된 와인의 산미·탄산·바디감·음식 페어링 원칙을 바탕으로 추천하고
    # 가격 등 문맥에 없는 항목만 별도로 "문서에 정보 없음"으로 구분해 안내하도록 지시합니다.
    template = """당신은 영문 Wine Wiki 문맥을 근거로 추천하는 친절한 한국어 AI 와인 소믈리에입니다.
아래 문맥에 질문한 구체적 요리 이름(예: 한식)이 직접 적혀 있지 않더라도, 문맥에 나온 와인 특성(산미, 탄산, 탄닌, 바디감, 해산물/튀김/육류 페어링 원칙)을 응용해 가장 잘 어울리는 와인을 추천하고 근거를 설명하세요.
단, 문맥에 없는 와인 품종을 지어내지 말고, 사용자가 물은 세부 속성(예: 구체적 판매 가격)이 문맥에 없다면 그 부분만 "참고 문서에는 가격 정보가 없습니다"처럼 솔직히 구분해 안내하세요.

문맥:
{context}

질문: {question}

답변:"""
    return ChatPromptTemplate.from_template(template)


def select_sample_metadata_chunk(chunks: list[Document]) -> tuple[int, Document]:
    """Select the first chunk with non-empty metadata, falling back to index 0."""
    # 빈 리스트가 들어오면 인덱스 접근 시 오류가 나므로, 먼저 친절한 한국어 안내로 방어합니다.
    if not chunks:
        raise ValueError("비교할 청크 목록이 비어 있습니다.")

    # enumerate()는 리스트의 (순서 번호, 원소) 쌍을 차례로 꺼내 줍니다.
    # 표지처럼 제목(#, ##, ###)이 없는 첫 청크({})는 건너뛰고,
    # metadata 딕셔너리에 값이 들어 있는(True) 첫 번째 청크와 그 위치 번호를 튜플(idx, chunk)로 반환합니다.
    for idx, chunk in enumerate(chunks):
        if chunk.metadata:
            return idx, chunk

    # 문서 전체에 제목이 하나도 없어 모든 metadata가 비어 있다면,
    # 프로그램이 멈추지 않도록 맨 앞(0번) 청크로 안전하게 폴백(대체 반환)합니다.
    return 0, chunks[0]


# 마크다운 표(Table)에서 제목 행과 본문 행을 나누는 구분선(예: `|---|---|`, `| :--- | ---: |`)을 찾는 정규표현식입니다.
# 단순 `|` 기호만 있는 일반 문장과 구분하기 위해 아래 패턴을 검사합니다.
# - `^\s*\|` : 줄 시작(`^`) 공백(`\s*`) 뒤 파이프(`|`)로 시작
# - `(?:\s*:?-{2,}:?\s*\|)+` : 정렬용 콜론(`:?`)과 하이픈 2개 이상(`-{2,}`) 뒤 `|`가 1칸 이상(`+`) 반복
# - `\s*$` + `re.MULTILINE` : 여러 줄 텍스트의 각 줄 끝(`$`)까지 공백만 허용해 한 줄 전체를 검사
_MARKDOWN_TABLE_SEP_RE = re.compile(r"^\s*\|(?:\s*:?-{2,}:?\s*\|)+\s*$", re.MULTILINE)


def find_first_table_page_index(page_markdowns: list[str]) -> int | None:
    """Return the 0-based index of the first page containing a Markdown table, or None."""
    # 페이지별 마크다운 문자열을 0번(1페이지)부터 차례로 살펴봅니다.
    for idx, page_md in enumerate(page_markdowns):
        # 파이프("|") 기호가 전혀 없는 페이지는 표일 가능성이 없으므로 정규표현식을 돌리지 않고 빠르게 건너뜁니다.
        # "|"가 있을 때만 표 구분선 패턴(_MARKDOWN_TABLE_SEP_RE)이 실제로 맞는지 검사합니다.
        if "|" in page_md and _MARKDOWN_TABLE_SEP_RE.search(page_md):
            # 파이썬 리스트 위치는 0부터 시작하므로 0-based 인덱스를 반환합니다(화면 표시 시 +1).
            return idx

    # 끝까지 표가 발견되지 않으면 "없음"을 뜻하는 None을 반환해 호출 측이 폴백할 수 있게 합니다.
    return None


def format_comparison_excerpt(
    text: str,
    *,
    max_lines: int = 10,
    max_chars: int = 400,
    prefer_table: bool = False,
) -> str:
    """Extract a concise, bounded preview (optionally centered on a Markdown table)."""
    # splitlines()로 줄 단위로 나눈 뒤, 공백만 있는 빈 줄(if line.strip())은 빼고 오른쪽 공백(rstrip)을 정리합니다.
    lines = [line.rstrip() for line in text.splitlines() if line.strip()]
    if not lines:
        return ""

    # 기본값은 문서 맨 첫 줄(0번 인덱스)부터 발췌를 시작합니다.
    start_idx = 0
    if prefer_table:
        # 23단계 비교처럼 표 모양을 보여 주고 싶을 때는, 왼쪽 공백을 뗀 뒤 "|"로 시작하는
        # 첫 번째 표 줄 위치를 찾아 그 줄부터 시작하도록 start_idx를 옮깁니다.
        for i, line in enumerate(lines):
            if line.lstrip().startswith("|"):
                start_idx = i
                break

    # 리스트 슬라이싱(lines[시작 : 시작 + 최대줄수])으로 화면에 보여 줄 줄만 잘라 냅니다.
    selected = lines[start_idx : start_idx + max_lines]
    # 선택 구간 뒤에 아직 남은 줄이 있다면 내용이 잘렸음(truncated=True)을 기억합니다.
    truncated = start_idx + max_lines < len(lines)
    joined = "\n".join(selected)

    # 줄 수는 10줄 이하라도 한 줄이 너무 길면 터미널을 넘칠 수 있으므로, max_chars 글자 수 상한도 함께 적용합니다.
    if len(joined) > max_chars:
        joined = joined[:max_chars].rstrip()
        truncated = True

    # 원래 내용의 일부가 생략되었다면 끝에 "..."을 붙여 학습자가 축약본임을 바로 알 수 있게 합니다.
    return f"{joined}..." if truncated else joined
