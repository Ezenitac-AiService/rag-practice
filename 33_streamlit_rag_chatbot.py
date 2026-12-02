"""
Lesson 10: Streamlit RAG Chatbot Connected to Pre-Indexed PDF
Knowledge Base.
"""

import os
import dotenv
import pymupdf
import streamlit as st
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from rag_helpers.llm_provider import invoke_with_fallback
from rag_helpers.rag_utils import (
    build_rag_prompt_template,
    format_docs_for_context,
    split_markdown_with_headers,
    validate_file_exists,
)

# ====================================================================
# [33단계] 웹 챗봇 + PDF RAG 결합
# - 32단계 웹 챗봇은 외부/내부 문서 지식이 없어 비공개 문서 질문에
#   답하지 못했습니다.
# - 23단계의 Chroma 벡터 저장소(chroma_db_modern)를 연결해 출처와 함께
#   근거 기반 답변을 제공합니다.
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

PDF_PATH = "전자정부웹사이트UIUX가이드라인.pdf"
CHROMA_MODERN_DIR = "./chroma_db_modern"
COLLECTION_NAME = "egov_uiux_modern"


@st.cache_resource(
    show_spinner="임베딩 모델과 벡터 저장소를 불러오는 중입니다...",
)
def load_retriever():
    """
    Load embeddings and pre-indexed Chroma retriever (building once if
    missing).
    """
    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-m3",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
    if os.path.exists(CHROMA_MODERN_DIR):
        vectorstore = Chroma(
            collection_name=COLLECTION_NAME,
            embedding_function=embeddings,
            persist_directory=CHROMA_MODERN_DIR,
        )
    else:
        validate_file_exists(PDF_PATH)
        pdf_doc = pymupdf.open(PDF_PATH)
        md_text = "\n\n".join(
            page.get_text("text") for page in pdf_doc
        )
        pdf_doc.close()
        chunks = split_markdown_with_headers(
            md_text,
            chunk_size=700,
            chunk_overlap=50,
        )
        for chunk in chunks:
            chunk.metadata.setdefault("source", PDF_PATH)
        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            collection_name=COLLECTION_NAME,
            persist_directory=CHROMA_MODERN_DIR,
        )
    return vectorstore.as_retriever(search_kwargs={"k": 4})


st.set_page_config(
    page_title="33단계: Streamlit RAG 챗봇",
    page_icon="📚",
    layout="centered",
    initial_sidebar_state="collapsed",
)
st.title("📚 33단계: Streamlit PDF RAG 챗봇")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 32단계: RAG 없는 기본 Streamlit 웹 챗봇을 "
        "구현했음\n"
        "- **[이번 단계]** 33단계: 사전 색인된 전자정부 UI/UX PDF "
        "벡터 저장소를 연결해 출처 기반 RAG 응답 제공\n"
        "- **[다음 단계]** 34단계: 코드에 고정된 PDF 대신 사용자가 "
        "브라우저에서 직접 문서를 업로드해 질의하는 기능 추가"
    )

retriever = load_retriever()
prompt_template = build_rag_prompt_template(
    "다음 전자정부 UI/UX 가이드라인 문맥"
)

if "messages_stage10" not in st.session_state:
    st.session_state.messages_stage10 = []

with st.sidebar:
    st.subheader("연결된 지식 베이스")
    st.write(f"- 문서: `{PDF_PATH}`")
    if st.button("대화 기록 초기화"):
        st.session_state.messages_stage10 = []
        st.rerun()

for msg in st.session_state.messages_stage10:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if query := st.chat_input(
    "가이드라인에 대해 질문하세요 (예: UI/UX 가이드라인의 목적은?)"
):
    st.session_state.messages_stage10.append(
        {"role": "user", "content": query}
    )
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        try:
            retrieved_docs = retriever.invoke(query)
            context_text = format_docs_for_context(retrieved_docs)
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
            sources = []
            for doc in retrieved_docs:
                label = " > ".join(
                    str(doc.metadata[k])
                    for k in ("h1", "h2", "h3")
                    if k in doc.metadata
                ) or doc.metadata.get("source", PDF_PATH)
                if label not in sources:
                    sources.append(label)

            source_footer = (
                "\n\n**참고 출처:** "
                + ", ".join(f"`{s}`" for s in sources[:3])
                if sources
                else ""
            )
            full_reply = f"{result.content}{source_footer}"
            if result.fallback_used and result.fallback_reason:
                st.caption(f"폴백 안내: {result.fallback_reason}")
            st.markdown(full_reply)
            st.caption(f"응답 제공자: {result.provider}")
        except Exception as exc:
            full_reply = (
                f"RAG 응답 생성 중 오류가 발생했습니다: {exc}"
            )
            st.error(full_reply)

    st.session_state.messages_stage10.append(
        {"role": "assistant", "content": full_reply}
    )
