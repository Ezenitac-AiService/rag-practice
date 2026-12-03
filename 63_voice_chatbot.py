"""Lesson 17: Voice-Enabled Basic Streamlit Chatbot (No RAG Yet)."""

import os
import dotenv
import streamlit as st
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
)

from rag_helpers.llm_provider import invoke_with_fallback
from rag_helpers.tts_service import synthesize_korean_speech

# ====================================================================
# [63단계] 음성 답변 지원 기본 웹 챗봇 (RAG 미연결)
# - 61·62단계에서 로컬 한국어 TTS 단독 스크립트와 모듈화 구조를
#   확인했습니다.
# - 이번 단계에서는 32단계 기본 웹 챗봇에 자동 음성 합성 토글(기본
#   ON)과 st.audio를 연결합니다.
# - 아직 사내 문서(RAG)는 연결되지 않았으므로, 64단계에서 RAG와 음성을
#   최종 통합합니다.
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
    page_title="63단계: 음성 지원 기본 웹 챗봇",
    page_icon="🔊",
    layout="centered",
    initial_sidebar_state="auto",
)
st.title("🔊 63단계: 음성 지원 기본 웹 챗봇")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 62단계: 로컬 CPU 한국어 TTS로 `.wav` 파일 "
        "생성을 확인했음\n"
        "- **[이번 단계]** 63단계: 기본 웹 챗봇에 자동 음성 합성 "
        "토글(기본 ON)과 인라인 오디오 플레이어 연결\n"
        "- **[다음 단계]** 64단계: 카테고리 문서 RAG 및 와인 "
        "소믈리에와 로컬 한국어 음성을 완전 통합"
    )

if "messages_stage17" not in st.session_state:
    st.session_state.messages_stage17 = []

with st.sidebar:
    st.subheader("음성 설정 (로컬 CPU TTS)")
    auto_voice = st.toggle("자동 음성 답변 (Auto-Voice)", value=True)
    voice_name = st.selectbox(
        "목소리 스타일",
        ["M1", "M2", "F1", "F2", "F3"],
        index=0,
    )
    st.caption(
        "최초 음성 생성 시 모델 파일(~400MB)이 로컬 캐시에 1회 자동 "
        "저장됩니다."
    )
    if st.button("대화 기록 초기화"):
        st.session_state.messages_stage17 = []
        st.rerun()

for msg in st.session_state.messages_stage17:
    # 기본 채팅 UI는 32_streamlit_chatbot.py, TTS 모듈은 62_local_korean_tts.py
    # 참고. 여기서는 각 말풍선에 저장된 audio 바이트를 다시 재생합니다.
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("audio"):
            # [새 개념 1] st.audio(): WAV 바이트 데이터를 브라우저 내장
            # 오디오 플레이어로 렌더링합니다.
            st.audio(msg["audio"], format="audio/wav")

if prompt := st.chat_input(
    "질문을 입력하세요 (음성으로도 답변합니다)..."
):
    st.session_state.messages_stage17.append(
        {"role": "user", "content": prompt}
    )
    with st.chat_message("user"):
        st.markdown(prompt)

    history_messages = [
        SystemMessage(
            content=(
                "당신은 친절한 한국어 AI 어시스턴트입니다. "
                "음성으로 읽기 좋도록 핵심 내용을 간결하고 "
                "자연스러운 한국어 문장으로 답변하세요."
            )
        )
    ]
    for item in st.session_state.messages_stage17:
        if item["role"] == "user":
            history_messages.append(
                HumanMessage(content=item["content"])
            )
        else:
            history_messages.append(
                AIMessage(content=item["content"])
            )

    audio_bytes: bytes | None = None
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

            if auto_voice:
                # [새 개념 2] 음성 합성 실패 격리(Graceful Degradation)
                # - TTS에 실패해도 이미 생성된 텍스트 답변은 깨지지 않도록
                #   별도의 try/except로 감싸 경고(st.warning)만 띄웁니다.
                try:
                    with st.spinner(
                        "로컬 한국어 음성을 생성하는 중입니다..."
                    ):
                        speech = synthesize_korean_speech(
                            reply_text,
                            voice_name=voice_name,
                        )
                        audio_bytes = speech.wav_bytes
                    st.audio(audio_bytes, format="audio/wav")
                except Exception as tts_exc:
                    st.warning(
                        f"음성 합성을 건너뛰었습니다(텍스트 답변은 "
                        f"정상 제공): {tts_exc}"
                    )
        except RuntimeError as exc:
            reply_text = f"응답 생성 중 오류가 발생했습니다: {exc}"
            st.error(reply_text)

    st.session_state.messages_stage17.append(
        {
            "role": "assistant",
            "content": reply_text,
            "audio": audio_bytes,
        }
    )
