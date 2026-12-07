"""Lesson 49: Multi-Format Document Ingestion RAG Chatbot."""

import os
import dotenv
import streamlit as st
from langchain_huggingface import HuggingFaceEmbeddings

from rag_helpers.category_store import CategoryVectorStore
from rag_helpers.document_parsers import parse_uploaded_bytes
from rag_helpers.llm_provider import invoke_with_fallback
from rag_helpers.rag_utils import (
    build_rag_prompt_template,
    format_docs_for_context,
)

# ====================================================================
# [49단계] 다양한 문서 형식 지원 RAG 업그레이드
# - 42단계에서는 .txt와 .pdf만 처리할 수 있었습니다.
# - 이번 단계에서는 .txt, .md, .html, .pdf, .pptx, .xlsx 6종을 순수
#   파이썬 파서로 정규화하고,
# 구형 .ppt나 손상된 파일 업로드 시 앱이 죽지 않고 친절한 한국어
# 안내를 제공합니다.
# ====================================================================
dotenv.load_dotenv(".env")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
GROQ_MODEL = (
    (os.getenv("GROQ_MODEL")
    or "").strip() or "openai/gpt-oss-120b"
)
OLLAMA_MODEL = (
    (os.getenv("OLLAMA_MODEL")
    or "").strip() or "gemma4:e4b"
)
LLM_PROVIDER = (os.getenv("LLM_PROVIDER") or "").strip() or "auto"

CHROMA_CATEGORIES_DIR = "./chroma_db_categories"


@st.cache_resource(
    show_spinner=(
        "임베딩 모델과 카테고리 저장소를 불러오는 중입니다..."
    ),
)
def load_category_store() -> CategoryVectorStore:
    """
    Initialize shared embeddings and persistent CategoryVectorStore.
    """
    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-m3",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
    store = CategoryVectorStore(CHROMA_CATEGORIES_DIR, embeddings)
    if not store.list_categories():
        store.create_category("기본 문서")
    return store


st.set_page_config(
    page_title="49단계: 다중 문서 형식 RAG",
    page_icon="📑",
    layout="centered",
    initial_sidebar_state="auto",
)
st.title("📑 49단계: 다중 문서 형식 지원 RAG 챗봇")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 43~48단계: `.txt`/`.md`, `.html`, `.pptx`/`.ppt`, "
        "`.xlsx`, 디지털/스캔 `.pdf` 파싱 기초를 익혔음\n"
        "- **[이번 단계]** 49단계: `.txt`, `.md`, `.html`, `.pdf`(빈 페이지 "
        "OCR 폴백), `.pptx`, `.xlsx` 통합 파싱 및 안전 안내\n"
        "- **[다음 단계]** 51단계: 영문 Wine Wiki 데이터를 수집해 "
        "한국어로 교차언어 검색하는 특화 RAG 구축"
    )

store = load_category_store()
prompt_template = build_rag_prompt_template(
    "선택된 카테고리의 다중 형식 문서 문맥"
)

if "messages_stage13" not in st.session_state:
    st.session_state.messages_stage13 = []

with st.sidebar:
    st.subheader("1. 카테고리 선택")
    new_category = st.text_input(
        "새 카테고리 이름",
        placeholder="예: 카페메뉴, 발표자료",
    )
    if st.button("카테고리 생성") and new_category.strip():
        store.create_category(new_category.strip())
        st.rerun()

    selected_category = st.selectbox(
        "대상 카테고리",
        store.list_categories(),
    )
    stats = store.get_category_stats(selected_category)
    st.caption(
        f"청크: {stats['document_count']}개 | 파일: "
        f"{', '.join(stats['sources']) or '없음'}"
    )

    st.divider()
    st.subheader("2. 다중 형식 문서 등록")
    st.caption(
        "지원: .txt, .md, .html, .pdf, .pptx, .xlsx (.ppt는 안내 "
        "메시지 출력)"
    )
    # [새 개념] 다중 포맷 일괄 업로드(accept_multiple_files=True)
    # - 카테고리 관리 구조는 42_category_rag_chatbot.py 참고.
    # - accept_multiple_files=True를 켜면 st.file_uploader가 단일 객체가
    #   아닌 UploadedFile 리스트를 반환하므로 for 루프로 순회해 등록합니다.
    uploaded_files = st.file_uploader(
        "파일 선택 (복수 선택 가능)",
        type=["txt", "md", "html", "pdf", "pptx", "ppt", "xlsx"],
        accept_multiple_files=True,
    )
    if uploaded_files and st.button("선택한 파일 일괄 등록"):
        # 43~48단계 확장자별 파서 원리를 모듈화한
        # parse_uploaded_bytes()가 확장자별 파서를 자동 선택합니다.
        # PDF의 비어 있는(이미지형) 페이지는 RapidOCR로 폴백하며,
        # 아직 53단계 Vision LLM 실습 전이므로 Vision LLM은
        # 한국어 스캔·표·도표 확장 경로로 주석으로만 안내합니다.
        for file_obj in uploaded_files:
            parsed = parse_uploaded_bytes(
                file_obj.name,
                file_obj.getvalue(),
            )
            if parsed.error_message:
                st.warning(parsed.error_message)
            else:
                count = store.upsert_document_chunks(
                    selected_category,
                    parsed.filename,
                    parsed.chunks,
                )
                st.success(
                    f"`{parsed.filename}` ({parsed.file_format}) → "
                    f"{count}개 청크 등록 완료"
                )

for msg in st.session_state.messages_stage13:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if query := st.chat_input(
    f"[{selected_category}] 다중 형식 문서에 대해 질문하세요..."
):
    st.session_state.messages_stage13.append(
        {"role": "user", "content": query}
    )
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        docs = store.query_category(selected_category, query, k=4)
        if not docs:
            reply = (
                f"'{selected_category}' 카테고리에 등록된 문서가 "
                f"없습니다. 왼쪽에서 문서를 먼저 등록해 주세요."
            )
            st.warning(reply)
        else:
            try:
                context_text = format_docs_for_context(docs)
                prompt_messages = prompt_template.format_messages(
                    context=context_text,
                    question=query,
                )
                result = invoke_with_fallback(
                    prompt_messages,
                    temperature=0.0,
                    provider_mode=LLM_PROVIDER,
                    groq_api_key=GROQ_API_KEY,
                    groq_model=GROQ_MODEL,
                    ollama_model=OLLAMA_MODEL,
                )
                source_tags = []
                for d in docs:
                    src = d.metadata.get("source", "")
                    loc = d.metadata.get("location", "")
                    tag = f"{src} ({loc})" if loc else src
                    if tag and tag not in source_tags:
                        source_tags.append(tag)
                footer = (
                    "\n\n**참고 출처:** "
                    + ", ".join(f"`{t}`" for t in source_tags[:4])
                    if source_tags else ""
                )
                reply = f"{result.content}{footer}"
                if result.fallback_used and result.fallback_reason:
                    st.caption(f"폴백 안내: {result.fallback_reason}")
                st.markdown(reply)
                st.caption(
                    f"응답 제공자: {result.provider} | 카테고리: "
                    f"{selected_category}"
                )
            except Exception as exc:
                reply = f"질의 처리 중 오류가 발생했습니다: {exc}"
                st.error(reply)

    st.session_state.messages_stage13.append(
        {"role": "assistant", "content": reply}
    )
