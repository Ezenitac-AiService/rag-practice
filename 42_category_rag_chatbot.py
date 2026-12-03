"""
Lesson 12: Category/Collection-Based Persistent Document RAG Chatbot.
"""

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
# [42단계] 카테고리 기반 영구 문서 RAG 챗봇
# - 34단계는 새로고침하면 문서가 사라지고, 주제별 폴더/카테고리 구분이
#   불가능했습니다.
# - Chroma 영구 저장소(chroma_db_categories)와 CategoryVectorStore를
#   도입해
# 카테고리를 생성하고, 문서를 영구 등록(동일 파일명은 덮어쓰기)하며,
# 선택 카테고리만 검색합니다.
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
    page_title="42단계: 카테고리 영구 RAG",
    page_icon="🗂️",
    layout="centered",
    initial_sidebar_state="auto",
)
st.title("🗂️ 42단계: 카테고리 기반 영구 문서 RAG 챗봇")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 41단계: 세션 메모리에만 저장되는 일회성 "
        "업로드 RAG를 구현했음\n"
        "- **[이번 단계]** 42단계: 영구 카테고리 생성·문서 등록(중복 "
        "파일명 자동 교체)·카테고리별 검색 구현\n"
        "- **[다음 단계]** 43단계: `.txt`/`.pdf`를 넘어 `.md`, "
        "`.html`, `.pptx`, `.xlsx`까지 지원하는 다중 포맷 업그레이드"
    )

store = load_category_store()
prompt_template = build_rag_prompt_template(
    "선택된 카테고리의 영구 문서 문맥"
)

if "messages_stage12" not in st.session_state:
    st.session_state.messages_stage12 = []

with st.sidebar:
    # [새 개념 1] 영구 카테고리(컬렉션) 생성 및 통계 확인
    # - 34_web_doc_upload_rag.py의 임시 세션 저장소와 달리, 여기서 만든
    #   카테고리는 디스크(./chroma_db_categories)에 영구 보관됩니다.
    st.subheader("1. 카테고리 생성/선택")
    new_category = st.text_input(
        "새 카테고리 이름",
        placeholder="예: 인사규정, 제품매뉴얼",
    )
    # .strip()으로 앞뒤 공백을 뺀 값이 비어 있지 않을 때만 생성합니다.
    if st.button("카테고리 생성") and new_category.strip():
        store.create_category(new_category.strip())
        st.success(f"카테고리 '{new_category.strip()}' 준비 완료!")
        # 사이드바 선택 목록에 새 카테고리가 바로 뜨도록 화면을 새로고침
        # 합니다(st.rerun 설명은 33_streamlit_rag_chatbot.py 참고).
        st.rerun()

    categories = store.list_categories()
    selected_category = st.selectbox(
        "질의 및 등록 대상 카테고리",
        categories,
    )

    # 현재 선택된 카테고리에 저장된 청크 수와 파일 목록을 조회해
    # 안내 문구(st.caption)로 보여줍니다.
    stats = store.get_category_stats(selected_category)
    st.caption(
        f"등록 청크 수: {stats['document_count']}개 | 파일: "
        f"{', '.join(stats['sources']) or '없음'}"
    )

    st.divider()
    st.subheader("2. 문서 영구 등록 (.txt, .pdf)")
    uploaded_file = st.file_uploader(
        "문서 업로드",
        type=["txt", "pdf"],
    )
    if uploaded_file is not None and st.button("카테고리에 저장"):
        parsed = parse_uploaded_bytes(
            uploaded_file.name,
            uploaded_file.getvalue(),
        )
        if parsed.error_message:
            st.error(parsed.error_message)
        else:
            # [새 개념 2] upsert_document_chunks(삽입+교체)
            # - 41_category_store_base.py 원리를 모듈화한 메서드로, 같은
            #   파일을 다시 올리면 기존 청크를 지우고 새 청크로 교체합니다.
            count = store.upsert_document_chunks(
                selected_category,
                parsed.filename,
                parsed.chunks,
            )
            st.success(
                f"'{selected_category}'에 '{parsed.filename}' 저장 "
                f"완료 ({count}개 청크, 재업로드 시 기존 내용 교체)"
            )
            st.rerun()

for msg in st.session_state.messages_stage12:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if query := st.chat_input(
    f"[{selected_category}] 카테고리에서 질문하세요..."
):
    st.session_state.messages_stage12.append(
        {"role": "user", "content": query}
    )
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        docs = store.query_category(selected_category, query, k=4)
        if not docs:
            reply = (
                f"선택한 '{selected_category}' 카테고리에 등록된 "
                f"문서가 아직 없습니다. 왼쪽에서 문서를 등록해 "
                f"주세요."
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
                sources = sorted({
                    str(d.metadata.get("source", ""))
                    for d in docs if d.metadata.get("source")
                })
                footer = (
                    "\n\n**참고 출처:** "
                    + ", ".join(f"`{s}`" for s in sources)
                    if sources else ""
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

    st.session_state.messages_stage12.append(
        {"role": "assistant", "content": reply}
    )
