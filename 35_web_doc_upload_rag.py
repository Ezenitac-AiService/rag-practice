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
# [35단계] 웹 문서 업로드 RAG 챗봇 (세션 격리형)
# - 기본 챗봇 구조는 32_streamlit_chatbot.py, @st.cache_resource·
#   사이드바·RAG 검색 흐름은 33_streamlit_rag_chatbot.py,
#   st.file_uploader 바이트 수신 기초는 34_streamlit_file_upload_base.py
#   참고.
# - 이번 단계에서는 업로드한 문서 바이트를 세션 전용 임시 FAISS에
#   색인해 바로 질의하는 흐름을 완성합니다.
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
    page_title="35단계: 세션 문서 업로드 RAG",
    page_icon="📤",
    layout="centered",
    initial_sidebar_state="auto",
)
st.title("📤 35단계: 웹 문서 업로드 RAG 챗봇 (세션 격리)")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 34단계: `st.file_uploader`로 파일을 받아 "
        "서버 폴더에 저장·확인하는 기초를 실습했음\n"
        "- **[이번 단계]** 35단계: 브라우저에서 문서를 업로드해 현재 "
        "세션 전용 FAISS에 색인하고 질의\n"
        "- **[다음 단계]** 41단계: 새로고침 후에도 유지되는 영구 "
        "카테고리/컬렉션별 문서 관리로 업그레이드"
    )

embeddings = load_embeddings()
prompt_template = build_rag_prompt_template(
    "현재 세션에 업로드된 문서 문맥"
)

# [새 개념 1] 세션 전용 벡터 저장소·파일 목록 상태 초기화
# - session_vectorstore_35은 브라우저 탭(세션) 메모리에만 존재하므로
#   새로고침하거나 탭을 닫으면 사라집니다(영구 저장은 41~42단계에서
#   다룹니다).
if "session_vectorstore_35" not in st.session_state:
    st.session_state.session_vectorstore_35 = None
if "session_files_35" not in st.session_state:
    st.session_state.session_files_35 = []
if "messages_stage35" not in st.session_state:
    st.session_state.messages_stage35 = []

with st.sidebar:
    st.subheader("현재 세션 문서 등록")
    # [새 개념 2] st.file_uploader와 UploadedFile 객체
    # - 사용자가 브라우저에서 파일을 고르면 UploadedFile 객체가 반환되고,
    #   아직 고르지 않았으면 None이 됩니다. type=["txt", "pdf"]로 허용할
    #   확장자를 제한합니다.
    uploaded_file = st.file_uploader(
        "문서 업로드 (.txt, .pdf)",
        type=["txt", "pdf"],
    )
    if uploaded_file is not None and st.button("세션에 문서 등록"):
        # uploaded_file.name은 파일 이름, .getvalue()는 파일 내용을
        # 이진 데이터(bytes) 그대로 꺼내는 메서드입니다.
        # parse_uploaded_bytes()는 이 바이트를 읽어 청크로 나눕니다.
        parsed = parse_uploaded_bytes(
            uploaded_file.name,
            uploaded_file.getvalue(),
        )
        if parsed.error_message:
            st.error(parsed.error_message)
        else:
            # [새 개념 3] 첫 문서 vs 추가 문서 색인 분기
            # - 첫 문서일 때는 FAISS.from_documents()로 새 저장소를 만들고,
            #   두 번째 문서부터는 add_documents()로 기존 저장소에 이어
            #   붙입니다.
            if st.session_state.session_vectorstore_35 is None:
                st.session_state.session_vectorstore_35 = (
                    FAISS.from_documents(
                        parsed.chunks,
                        embeddings,
                    )
                )
            else:
                st.session_state.session_vectorstore_35.add_documents(
                    parsed.chunks
                )
            if (
                parsed.filename
                not in st.session_state.session_files_35
            ):
                st.session_state.session_files_35.append(
                    parsed.filename
                )
            st.success(
                f"'{parsed.filename}' 등록 완료! (색인된 청크: "
                f"{len(parsed.chunks)}개)"
            )

    # st.divider(): 위아래 영역을 시각적으로 나누는 가로 구분선입니다.
    st.divider()
    st.write("**현재 세션 문서 목록** (새로고침 시 사라짐)")
    if st.session_state.session_files_35:
        for fname in st.session_state.session_files_35:
            st.write(f"- `{fname}`")
    else:
        st.caption("아직 등록된 문서가 없습니다.")

for msg in st.session_state.messages_stage35:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if query := st.chat_input("업로드한 문서에 대해 질문하세요..."):
    st.session_state.messages_stage35.append(
        {"role": "user", "content": query}
    )
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        if st.session_state.session_vectorstore_35 is None:
            reply = (
                "먼저 왼쪽 사이드바에서 문서를 업로드하고 '세션에 "
                "문서 등록' 버튼을 눌러 주세요."
            )
            st.warning(reply)
        else:
            try:
                vs = st.session_state.session_vectorstore_35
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
                # [새 개념 4] 세트 컴프리헨션 { ... }으로 중복 출처 제거
                # - sorted({...})는 중복 없는 집합(set)을 만든 뒤 가나다순으로
                #   정렬해 리스트로 돌려줍니다.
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

    st.session_state.messages_stage35.append(
        {"role": "assistant", "content": reply}
    )
