"""Lesson 11: Session-Isolated Web Document-Upload RAG Chatbot."""

import os
import dotenv
import streamlit as st
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from rag_helpers.document_parsers import parse_uploaded_bytes
from rag_helpers.llm_provider import invoke_with_fallback
from rag_helpers.rag_utils import (
    build_rag_prompt_template,
    format_docs_for_context,
)

# ====================================================================
# [34단계] 웹 문서 업로드 RAG 챗봇 (세션 격리형)
# - 33단계에서는 코드에 고정된 PDF만 질문할 수 있었습니다.
# - 이번 단계에서는 브라우저에서 문서를 직접 업로드해 즉시 색인하고
#   질의합니다.
# - 단, FAISS 벡터 저장소를 st.session_state(메모리)에만 보관하므로
#   새로고침 시 초기화되고
#   주제별 카테고리 분류가 어렵다는 한계를 체험합니다.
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


@st.cache_resource(
    show_spinner="임베딩 모델(BAAI/bge-m3)을 불러오는 중입니다...",
)
def load_embeddings():
    """Load shared multilingual CPU embeddings."""
    return HuggingFaceEmbeddings(
        model_name="BAAI/bge-m3",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


st.set_page_config(
    page_title="34단계: 세션 문서 업로드 RAG",
    page_icon="📤",
    layout="centered",
    initial_sidebar_state="auto",
)
st.title("📤 34단계: 웹 문서 업로드 RAG 챗봇 (세션 격리)")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 33단계: 고정된 PDF 벡터 저장소 기반 웹 "
        "RAG 챗봇을 구현했음\n"
        "- **[이번 단계]** 34단계: 브라우저에서 문서를 업로드해 현재 "
        "세션 전용 FAISS에 색인하고 질의\n"
        "- **[다음 단계]** 41단계: 새로고침 후에도 유지되는 영구 "
        "카테고리/컬렉션별 문서 관리로 업그레이드"
    )

embeddings = load_embeddings()
prompt_template = build_rag_prompt_template(
    "현재 세션에 업로드된 문서 문맥"
)

if "session_vectorstore_11" not in st.session_state:
    st.session_state.session_vectorstore_11 = None
if "session_files_11" not in st.session_state:
    st.session_state.session_files_11 = []
if "messages_stage11" not in st.session_state:
    st.session_state.messages_stage11 = []

with st.sidebar:
    st.subheader("현재 세션 문서 등록")
    uploaded_file = st.file_uploader(
        "문서 업로드 (.txt, .pdf)",
        type=["txt", "pdf"],
    )
    if uploaded_file is not None and st.button("세션에 문서 등록"):
        parsed = parse_uploaded_bytes(
            uploaded_file.name,
            uploaded_file.getvalue(),
        )
        if parsed.error_message:
            st.error(parsed.error_message)
        else:
            if st.session_state.session_vectorstore_11 is None:
                st.session_state.session_vectorstore_11 = (
                    FAISS.from_documents(
                    parsed.chunks,
                        embeddings,
                    )
                )
            else:
                st.session_state.session_vectorstore_11.add_documents(
                    parsed.chunks
                )
            if (
                parsed.filename
                not in st.session_state.session_files_11
            ):
                st.session_state.session_files_11.append(
                    parsed.filename
                )
            st.success(
                f"'{parsed.filename}' 등록 완료! (색인된 청크: "
                f"{len(parsed.chunks)}개)"
            )

    st.divider()
    st.write("**현재 세션 문서 목록** (새로고침 시 사라짐)")
    if st.session_state.session_files_11:
        for fname in st.session_state.session_files_11:
            st.write(f"- `{fname}`")
    else:
        st.caption("아직 등록된 문서가 없습니다.")

for msg in st.session_state.messages_stage11:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if query := st.chat_input("업로드한 문서에 대해 질문하세요..."):
    st.session_state.messages_stage11.append(
        {"role": "user", "content": query}
    )
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        if st.session_state.session_vectorstore_11 is None:
            reply = (
                "먼저 왼쪽 사이드바에서 문서를 업로드하고 '세션에 "
                "문서 등록' 버튼을 눌러 주세요."
            )
            st.warning(reply)
        else:
            try:
                vs = st.session_state.session_vectorstore_11
                retriever = vs.as_retriever(search_kwargs={"k": 4})
                docs = retriever.invoke(query)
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
                st.caption(f"응답 제공자: {result.provider}")
            except Exception as exc:
                reply = f"질의 처리 중 오류가 발생했습니다: {exc}"
                st.error(reply)

    st.session_state.messages_stage11.append(
        {"role": "assistant", "content": reply}
    )
