"""Lesson 9: Basic Streamlit Web Chatbot (No RAG Yet)."""

# 운영체제 환경변수(os.getenv)를 읽기 위한 파이썬 표준 라이브러리입니다.
import os

# .env 파일에 적어둔 API 키나 설정값을 환경변수로 불러오는 라이브러리입니다.
import dotenv

# 웹 화면(버튼, 입력창, 채팅 말풍선 등)을 파이썬 코드만으로 쉽게 만들게 해주는 Streamlit입니다.
import streamlit as st

# LangChain에서 대화 참여자별 역할(시스템 지시, 사용자 질문, AI 답변)을 구분하기 위한 메시지 클래스들입니다.
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
)

# 프로젝트 내부 헬퍼 모듈로, 설정된 LLM(Groq 또는 Ollama)을 호출하고
# 실패 시 대체 모델로 넘기는(fallback) 함수입니다.
from rag_helpers.llm_provider import invoke_with_fallback

# ====================================================================
# [32단계] 웹 프레임워크(Streamlit) 기본 챗봇 - 브라우저 채팅 상태
# 관리 익히기
# - 1~23단계의 터미널(CLI) 실행을 넘어, 브라우저에서 대화 기록을
#   유지하는 웹 UI를 만듭니다.
# - 아직 사내 문서(RAG)는 연결하지 않아 내부 규정 질문에는 답하지
#   못하는 한계를 체험합니다.
# ====================================================================

# 현재 폴더(또는 지정 경로)의 .env 파일을 읽어 환경변수에 등록합니다.
# 실제 API 키를 코드에 직접 쓰지 않고 안전하게 관리하기 위한 습관입니다.
dotenv.load_dotenv(".env")

# Groq API 키를 읽어오고, 앞뒤 불필요한 공백(.strip())을 제거합니다. 키가 없으면 빈 문자열("")이 됩니다.
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()

# 사용할 Groq 모델명을 가져옵니다. 환경변수가 비어 있으면 기본값("openai/gpt-oss-120b")을 사용합니다.
GROQ_MODEL = (
    (os.getenv("GROQ_MODEL")
    or "").strip() or "openai/gpt-oss-120b"
)

# 로컬 환경 등에서 사용하는 Ollama 모델명을 가져옵니다. 미설정 시 기본값("gemma4:e4b")을 사용합니다.
OLLAMA_MODEL = (
    (os.getenv("OLLAMA_MODEL")
    or "").strip() or "gemma4:e4b"
)

# 어떤 LLM 제공자를 우선 사용할지 정하는 모드입니다(예: "auto", "groq", "ollama"). 기본값은 "auto"입니다.
LLM_PROVIDER = (os.getenv("LLM_PROVIDER") or "").strip() or "auto"

# [중요] Streamlit 페이지의 기본 설정을 지정합니다.
# 반드시 다른 st.* 화면 출력 명령보다 위쪽(가능하면 파일 상단)에 한 번만 호출해야 합니다.
st.set_page_config(
    page_title="32단계: 기본 Streamlit 웹 챗봇",  # 브라우저 탭에 표시될 제목
    page_icon="💬",  # 브라우저 탭 왼쪽에 표시될 아이콘
    layout="centered",  # 콘텐츠를 화면 가운데에 모아 보기 편하게 배치 ("wide"로 하면 넓게 사용)
    initial_sidebar_state="collapsed",  # 처음 열릴 때 왼쪽 사이드바를 접어둔 상태로 시작
)

# 웹 페이지 본문 최상단에 큰 제목(<h1> 수준)을 표시합니다.
st.title("💬 32단계: 기본 Streamlit 웹 챗봇")

# 클릭해서 펼치거나 접을 수 있는 상자(expander)를 만듭니다.
# expanded=False이므로 처음에는 접혀 있고, 훈련생이 제목을 눌러 펼칠 수 있습니다.
with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    # st.markdown()을 사용하면 굵은 글씨(**), 글머리 기호(-) 등
    # 마크다운 문법으로 깔끔하게 안내문을 출력할 수 있습니다.
    st.markdown(
        "- **[이전 단계]** 31단계: LLM/RAG 없이 `st.session_state`로 "
        "웹 채팅 UI 기초를 구현했음\n"
        "- **[이번 단계]** 32단계: Streamlit(`st.chat_message`, "
        "`st.session_state`)으로 멀티턴 웹 챗봇 구현 (RAG 미연결)\n"
        "- **[다음 단계]** 33단계: 웹 챗봇에 PDF 벡터 저장소(RAG)를 "
        "연결해 근거 기반 답변 제공"
    )

# [핵심 개념] Streamlit은 사용자가 버튼을 누르거나 메시지를 입력할 때마다 스크립트를 위에서 아래로 다시 실행(rerun)합니다.
# 일반 파이썬 변수(list 등)는 다시 실행될 때마다 초기화되므로,
# 브라우저 탭이 유지되는 동안 대화 내역을 보존하려면 반드시 st.session_state에 저장해야 합니다.
# "messages_stage"라는 키가 아직 없다면 빈 리스트([])로 초기화합니다.
if "messages_stage" not in st.session_state:
    st.session_state.messages_stage = []

# with st.sidebar: 블록 안에 넣은 요소들은 화면 왼쪽의 사이드바 영역에 배치됩니다.
with st.sidebar:
    # 사이드바 안에 소제목(<h3> 수준)을 표시합니다.
    st.subheader("대화 관리")

    # "대화 기록 초기화" 버튼을 만듭니다. 사용자가 이 버튼을 클릭한 그 순간에만 if 블록 안이 실행됩니다.
    if st.button("대화 기록 초기화"):
        # 저장해 둔 대화 목록을 빈 리스트로 비웁니다.
        st.session_state.messages_stage = []
        # 화면에 남아 있던 이전 채팅 UI를 즉시 깨끗하게 새로 그리기 위해 스크립트를 처음부터 다시 실행합니다.
        st.rerun()

    # 파란색 정보 안내 박스(st.info)를 띄워 이번 실습에서 확인해야 할 포인트를 알려줍니다.
    st.info(
        "실습 팁: '전자정부 웹사이트 UI/UX 가이드라인의 주요 "
        "목적은?'처럼 내부 문서를 물어보면 답하지 못하는 한계를 "
        "확인할 수 있습니다."
    )

# [화면 렌더링 1단계] 지금까지 쌓인 대화 기록(messages_stage)을 처음부터 끝까지 꺼내 화면에 그립니다.
# 각 msg는 {"role": "user" 또는 "assistant", "content": "메시지 내용"} 형태의 딕셔너리입니다.
for msg in st.session_state.messages_stage:
    # st.chat_message(role)은 역할("user" 또는 "assistant")에 맞는 채팅 말풍선 UI를 만들어 줍니다.
    with st.chat_message(msg["role"]):
        # 말풍선 안에 대화 내용을 마크다운 형태로 출력합니다.
        st.markdown(msg["content"])

# 화면 하단에 채팅 입력창을 만들고, 사용자가 문장을 입력해 Enter를 누르면 prompt 변수에 문자열이 들어옵니다.
# ( := 는 파이썬의 '바다코끼리 연산자'로, 입력값이 있을 때만 prompt에 할당하고 if 블록을 실행합니다.)
if prompt := st.chat_input("질문을 입력하세요..."):
    # 1) 사용자가 방금 입력한 질문을 세션 저장소(대화 기록)에 먼저 추가합니다.
    st.session_state.messages_stage.append(
        {"role": "user", "content": prompt}
    )
    # 2) 방금 입력한 사용자 질문을 화면의 'user' 말풍선에 즉시 표시합니다.
    #    (다음 rerun 때 위의 for 루프에서도 출력되지만, 지금 턴에서도 바로 보이게 하기 위해 출력합니다.)
    with st.chat_message("user"):
        st.markdown(prompt)

    # 3) LLM에게 "지금까지의 대화 맥락"을 전달하기 위해 LangChain 메시지 객체 리스트를 만듭니다.
    #    맨 앞에는 AI의 행동 규칙을 정하는 SystemMessage를 넣습니다.
    #    RAG(문서 검색)가 없으므로 모르는 문서 내용을 지어내지(환각/할루시네이션) 않도록 엄격히 지시합니다.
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

    # 저장된 대화 기록을 순회하며 역할에 맞게 HumanMessage(사용자) 또는 AIMessage(AI) 객체로 변환해 담습니다.
    # 이렇게 해야 AI가 이전 질문과 답변을 기억하는 '멀티턴(multi-turn)' 대화가 가능합니다.
    for item in st.session_state.messages_stage:
        if item["role"] == "user":
            history_messages.append(
                HumanMessage(content=item["content"])
            )
        else:
            history_messages.append(
                AIMessage(content=item["content"])
            )

    # 4) AI의 답변을 담을 'assistant' 말풍선을 화면에 열고 응답을 받아옵니다.
    with st.chat_message("assistant"):
        try:
            # 대화 이력(history_messages)과 모델/제공자 설정을 넘겨 LLM 응답을 요청합니다.
            # temperature=0.3은 창의성보다 일관되고 차분한 답변을
            # 유도하는 설정입니다(보통 0.0~1.0 사이 값 사용).
            result = invoke_with_fallback(
                history_messages,
                temperature=0.3,
                provider_mode=LLM_PROVIDER,
                groq_api_key=GROQ_API_KEY,
                groq_model=GROQ_MODEL,
                ollama_model=OLLAMA_MODEL,
            )
            # 모델이 생성한 최종 답변 텍스트를 꺼냅니다.
            reply_text = result.content

            # 주 모델 호출이 실패해 대체 모델(폴백, fallback)로 전환된
            # 경우, 그 사유를 작은 안내 문구(st.caption)로 보여줍니다.
            if result.fallback_used and result.fallback_reason:
                st.caption(f"폴백 안내: {result.fallback_reason}")

            # AI의 답변 본문을 말풍선 안에 출력합니다.
            st.markdown(reply_text)

            # 실제로 어떤 제공자(예: groq, ollama)가 이번 답변을 생성했는지 말풍선 아래에 작게 표시합니다.
            st.caption(f"응답 제공자: {result.provider}")
        except RuntimeError as exc:
            # API 키 누락, 서버 연결 실패 등 실행 중 오류가 발생하면
            # 앱 전체가 죽지 않도록 잡아서 빨간 에러 박스로 안내합니다.
            reply_text = f"응답 생성 중 오류가 발생했습니다: {exc}"
            st.error(reply_text)

    # 5) 이번 턴에서 생성된 AI 답변(또는 오류 메시지)도 세션 저장소에 기록해 다음 대화 맥락에 포함되도록 합니다.
    st.session_state.messages_stage.append(
        {"role": "assistant", "content": reply_text}
    )