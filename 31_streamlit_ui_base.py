"""
Lesson 31: Minimal Streamlit Web Chat UI Base (Session State Only, No
LLM/RAG).
"""

import streamlit as st

# ====================================================================
# [31단계] Streamlit 웹 챗봇 UI 최소 기초 (LLM·RAG 미연결)
# - 터미널(input/print) 대신 브라우저 채팅창(st.chat_message,
#   st.chat_input)과
# 대화 기록 유지(st.session_state)의 동작 원리만 가장 단순하게
# 체험합니다.
# - 고정 응답(에코/규칙)만 반환하므로, 다음 32단계에서 실제 LLM을
#   연결해 한계를 해결합니다.
# ====================================================================
st.set_page_config(
    page_title="31단계: 웹 챗봇 UI 기초",
    page_icon="💬",
    layout="centered",
    initial_sidebar_state="collapsed",
)
st.title("💬 31단계: Streamlit 웹 챗봇 UI 기초")
with st.expander("단계 안내 (이전 → 이번 → 다음)", expanded=False):
    st.markdown(
        "- **[이전 단계]** 23단계: 마크다운 구조 기반의 현대적 "
        "PDF RAG를 완성했음\n"
        "- **[이번 단계]** 31단계: LLM/RAG 없이 "
        "`st.session_state`로 대화 기록을 유지하는 웹 채팅 UI 기초\n"
        "- **[다음 단계]** 32단계: 이 웹 채팅 UI에 2-way LLM을 "
        "연결해 실제 AI 응답 생성"
    )

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "안녕하세요! 아직 LLM이 연결되지 않은 31단계 "
                "UI 기초 봇입니다. 아무 문장이나 입력해 보세요."
            ),
        }
    ]

# 화면이 새로고침(rerun)될 때마다 세션에 저장된 이전 대화를 다시 그려
# 줍니다.
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("메시지를 입력해 보세요..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )
    with st.chat_message("user"):
        st.markdown(prompt)

    # LLM 연결 전의 한계를 체험할 수 있도록 단순 규칙/에코 응답을
    # 생성합니다.
    turn_count = sum(
        1 for m in st.session_state.messages if m["role"] == "user"
    )
    reply = (
        f"**[에코 응답 #{turn_count}]** 입력하신 문장: `{prompt}`\n\n"
        "*(아직 AI 모델이 연결되지 않아 입력을 그대로 되돌려주고 "
        "있습니다. 32단계에서 2-way LLM을 연결합니다!)*"
    )
    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )
    with st.chat_message("assistant"):
        st.markdown(reply)
