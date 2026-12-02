"""Lesson 9: Basic Streamlit Web Chatbot (No RAG Yet)."""

import os
import dotenv
import streamlit as st
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
)

from rag_helpers.llm_provider import invoke_with_fallback

# ====================================================================
# [32단계] 웹 프레임워크(Streamlit) 기본 챗봇 - 브라우저 채팅 상태
# 관리 익히기
# - 1~23단계의 터미널(CLI) 실행을 넘어, 브라우저에서 대화 기록을
#   유지하는 웹 UI를 만듭니다.
# - 아직 사내 문서(RAG)는 연결하지 않아 내부 규정 질문에는 답하지
#   못하는 한계를 체험합니다.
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

st.set_page_config(
    page_title="32단계: 기본 Streamlit 웹 챗봇",
    page_icon="💬",
    layout="centered",
    initial_sidebar_state="collapsed",
)
st.title("💬 32단계: 기본 Streamlit 웹 챗봇")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 31단계: LLM/RAG 없이 `st.session_state`로 "
        "웹 채팅 UI 기초를 구현했음\n"
        "- **[이번 단계]** 32단계: Streamlit(`st.chat_message`, "
        "`st.session_state`)으로 멀티턴 웹 챗봇 구현 (RAG 미연결)\n"
        "- **[다음 단계]** 33단계: 웹 챗봇에 PDF 벡터 저장소(RAG)를 "
        "연결해 근거 기반 답변 제공"
    )

# st.session_state: 브라우저를 새로고침하기 전까지 대화 내역을
# 기억하는 Streamlit 세션 저장소입니다.
if "messages_stage9" not in st.session_state:
    st.session_state.messages_stage9 = []

with st.sidebar:
    st.subheader("대화 관리")
    if st.button("대화 기록 초기화"):
        st.session_state.messages_stage9 = []
        st.rerun()
    st.info(
        "실습 팁: '전자정부 웹사이트 UI/UX 가이드라인의 주요 "
        "목적은?'처럼 내부 문서를 물어보면 답하지 못하는 한계를 "
        "확인할 수 있습니다."
    )

# 기존 대화 기록을 화면에 순서대로 출력합니다.
for msg in st.session_state.messages_stage9:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("질문을 입력하세요..."):
    st.session_state.messages_stage9.append(
        {"role": "user", "content": prompt}
    )
    with st.chat_message("user"):
        st.markdown(prompt)

    # 최근 대화 맥락을 LangChain 메시지 객체 목록으로 변환합니다.
    history_messages = [
        SystemMessage(
            content=(
                "당신은 친절한 한국어 AI 어시스턴트입니다. "
                "참고 문서(RAG)가 연결되어 있지 않으므로, 모르는 "
                "사내 문서나 특정 가이드라인 내용은 지어내지 말고 "
                "모른다고 답하세요."
            )
        )
    ]
    for item in st.session_state.messages_stage9:
        if item["role"] == "user":
            history_messages.append(
                HumanMessage(content=item["content"])
            )
        else:
            history_messages.append(
                AIMessage(content=item["content"])
            )

    with st.chat_message("assistant"):
        try:
            result = invoke_with_fallback(
                history_messages,
                temperature=0.3,
                provider_mode=LLM_PROVIDER,
                groq_api_key=GROQ_API_KEY,
                groq_model=GROQ_MODEL,
                ollama_model=OLLAMA_MODEL,
            )
            reply_text = result.content
            if result.fallback_used and result.fallback_reason:
                st.caption(f"폴백 안내: {result.fallback_reason}")
            st.markdown(reply_text)
            st.caption(f"응답 제공자: {result.provider}")
        except RuntimeError as exc:
            reply_text = f"응답 생성 중 오류가 발생했습니다: {exc}"
            st.error(reply_text)

    st.session_state.messages_stage9.append(
        {"role": "assistant", "content": reply_text}
    )
