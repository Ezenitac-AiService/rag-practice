"""
Lesson 10: Streamlit RAG Chatbot Connected to Pre-Indexed PDF
Knowledge Base.
"""

from dataclasses import dataclass
import os
import dotenv
import pymupdf
import streamlit as st
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from rag_helpers.llm_provider import invoke_with_fallback
from rag_helpers.rag_eval import (
    verify_groundedness,
    verify_out_of_scope_refusal,
)
from rag_helpers.rag_utils import (
    build_rag_prompt_template,
    format_docs_for_context,
    split_markdown_with_headers,
    validate_file_exists,
)

# ====================================================================
# [33단계] 웹 챗봇 + PDF RAG 결합
# - .env 로드, st.set_page_config, st.session_state, st.chat_message,
#   st.chat_input, := 연산자 등 기본 웹 챗봇 구조는
#   32_streamlit_chatbot.py 참고.
# - 이번 단계에서는 리소스 캐싱(@st.cache_resource), 벡터 검색기
#   연결, 사이드바 초기화(st.rerun), 출처 표기, RAG Triad 자가 평가
#   패널 등 새로 등장한 기능을 집중적으로 익힙니다.
#   (마크다운 PDF 변환·Chroma 원리는 23~24단계 참고)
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


# [새 개념 1] @st.cache_resource 데코레이터(장식자)
# - '@'로 시작하는 문법은 아래 함수에 특별한 기능을 덧붙이는
#   데코레이터입니다.
# - Streamlit은 사용자가 버튼을 누르거나 입력할 때마다 스크립트를 처음부터
#   다시 실행(rerun)합니다(32_streamlit_chatbot.py 참고).
# - 임베딩 모델(BAAI/bge-m3)과 벡터 DB는 용량이 커서 매번 다시 불러오면
#   매우 느려지므로, @st.cache_resource를 붙여 메모리에 1번만 올려두고
#   재사용합니다. show_spinner는 로딩 중 화면에 띄울 안내 문구입니다.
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
    # 24_modern_pdf_rag.py에서 만든 Chroma 폴더가 이미 있으면 바로 불러오고,
    # 없으면 PDF를 읽어 처음 한 번만 벡터 저장소를 새로 생성합니다.
    if os.path.exists(CHROMA_MODERN_DIR):
        vectorstore = Chroma(
            collection_name=COLLECTION_NAME,
            embedding_function=embeddings,
            persist_directory=CHROMA_MODERN_DIR,
        )
    else:
        validate_file_exists(PDF_PATH)
        pdf_doc = pymupdf.open(PDF_PATH)
        # (page.get_text("text") for page in pdf_doc)는 페이지마다 글자를
        # 꺼내는 '제너레이터 표현식'으로, "\n\n".join(...)으로 한 문자열로
        # 합칩니다.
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
            # setdefault: 메타데이터에 "source" 키가 없을 때만 기본값을
            # 채워 넣습니다.
            chunk.metadata.setdefault("source", PDF_PATH)
        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            collection_name=COLLECTION_NAME,
            persist_directory=CHROMA_MODERN_DIR,
        )
    # as_retriever(search_kwargs={"k": 4}): 벡터 DB를 질문과 가장 비슷한
    # 상위 4개 문서 조각만 찾아주는 검색기(Retriever) 객체로 바꿉니다.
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

# 32_streamlit_chatbot.py와 동일한 기본 채팅 상태(messages_stage10) 외에,
# 자가 평가 패널에서 방금 받은 RAG 응답을 바로 점검할 수 있도록
# latest_rag_turn 상태를 추가로 초기화합니다.
if "messages_stage10" not in st.session_state:
    st.session_state.messages_stage10 = []
if "latest_rag_turn" not in st.session_state:
    st.session_state.latest_rag_turn = None


# [새 개념 2] @dataclass(frozen=True) 데이터 전용 클래스
# - 관련 있는 여러 값(이름, 모드, 문맥, 답변 등)을 하나로 묶는 설계도입니다.
# - frozen=True를 주면 한 번 만든 예시 데이터를 실수로 덮어쓰지 못하도록
#   안전하게 잠급니다(읽기 전용).
@dataclass(frozen=True)
class SelfEvaluationPreset:
    """Offline RAG Triad self-evaluation preset for learner practice."""

    label: str
    mode: str
    context: str
    answer: str
    required_facts: tuple[str, ...]
    upgrade_hint: str


SELF_EVAL_PRESETS: tuple[SelfEvaluationPreset, ...] = (
    SelfEvaluationPreset(
        label="정상 근거 답변 예시",
        mode="grounded",
        context="전자정부 웹사이트 UI/UX 가이드라인의 목적은 국민이 공공 웹사이트를 일관되고 편리하게 이용하도록 표준을 제시하는 데 있습니다.",
        answer="가이드라인의 목적은 국민이 공공 웹사이트를 일관되고 편리하게 이용하도록 표준을 제시하는 것입니다.",
        required_facts=("일관", "표준"),
        upgrade_hint="23단계 마크다운 구조 청킹과 33단계 프롬프트를 점검하세요.",
    ),
    SelfEvaluationPreset(
        label="환각(숫자 왜곡) 실패 예시",
        mode="grounded",
        context="제조사: 도요타 | 모델: RAV4 | 가격(만원): 4086000",
        answer="도요타 RAV4의 가격은 9999999만원입니다.",
        required_facts=("RAV4", "4086000"),
        upgrade_hint="프롬프트의 근거 제한 지침과 54단계 메타데이터 필터링을 점검하세요.",
    ),
    SelfEvaluationPreset(
        label="범위 밖 질문 거절 예시",
        mode="refusal",
        context="전자정부 웹사이트 UI/UX 가이드라인: 버튼과 입력창의 일관된 배치를 권장합니다.",
        answer="제공된 문서에서는 화성 탐사선의 발사 비용에 관한 정보를 확인할 수 없습니다.",
        required_facts=(),
        upgrade_hint="문맥 외 질문에 대해 모른다고 답하도록 거절 규칙을 점검하세요.",
    ),
)

# [새 개념 3] st.expander로 자가 평가(RAG Triad) 패널 만들기
# - expanded=False이므로 평소에는 접혀 있고, 훈련생이 필요할 때만 펼쳐
#   문맥 근거성·답변 관련성·거절 여부를 직접 실험해 볼 수 있습니다.
with st.expander("🔍 RAG 답변 근거성 자가 평가 (RAG Triad 체험)", expanded=False):
    st.caption(
        "검색된 문맥(Context)과 생성된 답변이 실제로 근거에 기반했는지 오프라인으로 즉시 점검합니다."
    )
    # 딕셔너리 컴프리헨션: 프리셋 목록을 {"예시 제목": 프리셋객체} 형태로
    # 빠르게 변환해, 드롭다운에서 고른 제목으로 바로 찾을 수 있게 합니다.
    preset_map = {item.label: item for item in SELF_EVAL_PRESETS}
    options = list(preset_map.keys())
    if st.session_state.latest_rag_turn is not None:
        options.append("최근 채팅 답변 직접 점검")

    # st.selectbox: 여러 보기 중 하나를 고르는 드롭다운 위젯입니다.
    # key="self_eval_preset"은 이 위젯의 선택값을 session_state에 기억할
    # 고유 이름표입니다.
    selected_label = st.selectbox(
        "평가 대상 선택",
        options=options,
        key="self_eval_preset",
    )
    if selected_label == "최근 채팅 답변 직접 점검" and st.session_state.latest_rag_turn:
        eval_context = st.session_state.latest_rag_turn["context"]
        eval_answer = st.session_state.latest_rag_turn["answer"]
        # st.text_input: 한 줄짜리 글자를 입력받는 위젯입니다.
        raw_facts = st.text_input(
            "필수 포함 근거 키워드 (쉼표로 구분)",
            value="UI/UX",
            key="self_eval_facts_input",
        )
        # 조건부 리스트 컴프리헨션: 쉼표로 나눈 뒤 앞뒤 공백을 제거하고,
        # 빈 문자열("")은 걸러내어 유효한 키워드만 리스트로 모읍니다.
        eval_facts = [f.strip() for f in raw_facts.split(",") if f.strip()]
        eval_mode = "grounded"
        eval_hint = "검색 개수(k)나 23단계 청킹 품질을 점검해 보세요."
    else:
        preset = preset_map[selected_label]
        eval_context = preset.context
        eval_answer = preset.answer
        eval_facts = list(preset.required_facts)
        eval_mode = preset.mode
        eval_hint = preset.upgrade_hint

    # st.text_area(..., disabled=True): 여러 줄 텍스트를 읽기 전용으로
    # 보여줍니다(훈련생이 문맥과 답변을 눈으로 비교할 수 있도록 출력).
    st.text_area("문맥(Context)", value=eval_context, height=70, disabled=True, key="self_eval_ctx_view")
    st.text_area("평가할 답변(Answer)", value=eval_answer, height=70, disabled=True, key="self_eval_ans_view")
    # st.button(..., width="stretch"): 버튼을 가로 폭 전체에 맞춰 꽉 차게
    # 배치합니다. 클릭한 턴에만 True가 되어 아래 검증 로직이 실행됩니다.
    if st.button("자가 평가 실행", key="run_self_eval_btn", width="stretch"):
        if eval_mode == "grounded" and not eval_facts:
            # st.warning: 노란색 주의 안내 상자를 표시합니다.
            st.warning("필수 포함 근거 키워드를 1개 이상 입력해 주세요.")
        else:
            if eval_mode == "refusal":
                eval_res = verify_out_of_scope_refusal(eval_context, eval_answer)
            else:
                eval_res = verify_groundedness(
                    eval_context,
                    eval_answer,
                    eval_facts,
                    upgrade_hint=eval_hint,
                )
            # 통과 시 초록색(st.success), 실패 시 빨간색(st.error)으로 어느
            # Triad 축이 실패했는지 한국어 진단을 출력합니다.
            if eval_res.passed:
                st.success("RAG Triad 검증 통과: 문맥 근거성·답변 관련성이 모두 충족되었습니다.")
            else:
                st.error(f"[{eval_res.failed_leg}] {eval_res.diagnosis}")

# [새 개념 4] st.sidebar와 st.rerun()
# - with st.sidebar: 블록 안의 위젯은 화면 왼쪽 접이식 사이드바에
#   배치됩니다.
with st.sidebar:
    st.subheader("연결된 지식 베이스")
    st.write(f"- 문서: `{PDF_PATH}`")
    if st.button("대화 기록 초기화", key="clear_chat_history_btn"):
        st.session_state.messages_stage10 = []
        st.session_state.latest_rag_turn = None
        # st.rerun(): 상태(session_state)를 비운 즉시 화면을 처음부터 다시
        # 그려 빈 채팅창을 바로 반영합니다.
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
            # [새 개념 5] RAG 파이프라인 실행 (검색 -> 문맥 조립 -> LLM 생성)
            # 1) 질문과 비슷한 문서 조각 4개를 벡터 DB에서 검색합니다.
            retrieved_docs = retriever.invoke(query)
            # 2) 검색된 여러 문서 조각을 하나의 문맥(Context) 문자열로 합칩니다.
            context_text = format_docs_for_context(retrieved_docs)
            prompt_messages = prompt_template.format_messages(
                context=context_text,
                question=query,
            )
            # 32단계(temperature=0.3)와 달리 RAG에서는 사실 왜곡을 막기 위해
            # temperature=0.0으로 설정해 가장 일관된 답변을 유도합니다.
            result = invoke_with_fallback(
                prompt_messages,
                temperature=0.0,
                provider_mode=LLM_PROVIDER,
                groq_api_key=GROQ_API_KEY,
                groq_model=GROQ_MODEL,
                ollama_model=OLLAMA_MODEL,
            )
            # [새 개념 6] 검색된 문서 메타데이터에서 참고 출처(제목 경로) 추출
            # h1 > h2 > h3 계층 제목이 있으면 이어 붙이고, 없으면 파일명(PDF_PATH)을
            # 대신 사용합니다('A or B'는 A가 비어 있을 때 B를 고르는 파이썬 관용구).
            sources = []
            for doc in retrieved_docs:
                label = " > ".join(
                    str(doc.metadata[k])
                    for k in ("h1", "h2", "h3")
                    if k in doc.metadata
                ) or doc.metadata.get("source", PDF_PATH)
                if label not in sources:
                    sources.append(label)

            # sources[:3]: 리스트 슬라이싱으로 출처가 너무 많을 때 상위 3개만
            # 답변 하단에 붙입니다.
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
            st.session_state.latest_rag_turn = {
                "context": context_text,
                "answer": result.content,
            }
        except Exception as exc:
            full_reply = (
                f"RAG 응답 생성 중 오류가 발생했습니다: {exc}"
            )
            st.error(full_reply)

    st.session_state.messages_stage10.append(
        {"role": "assistant", "content": full_reply}
    )
