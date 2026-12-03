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
if "latest_rag_turn" not in st.session_state:
    st.session_state.latest_rag_turn = None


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

with st.expander("🔍 RAG 답변 근거성 자가 평가 (RAG Triad 체험)", expanded=False):
    st.caption(
        "검색된 문맥(Context)과 생성된 답변이 실제로 근거에 기반했는지 오프라인으로 즉시 점검합니다."
    )
    preset_map = {item.label: item for item in SELF_EVAL_PRESETS}
    options = list(preset_map.keys())
    if st.session_state.latest_rag_turn is not None:
        options.append("최근 채팅 답변 직접 점검")

    selected_label = st.selectbox(
        "평가 대상 선택",
        options=options,
        key="self_eval_preset",
    )
    if selected_label == "최근 채팅 답변 직접 점검" and st.session_state.latest_rag_turn:
        eval_context = st.session_state.latest_rag_turn["context"]
        eval_answer = st.session_state.latest_rag_turn["answer"]
        raw_facts = st.text_input(
            "필수 포함 근거 키워드 (쉼표로 구분)",
            value="UI/UX",
            key="self_eval_facts_input",
        )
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

    st.text_area("문맥(Context)", value=eval_context, height=70, disabled=True, key="self_eval_ctx_view")
    st.text_area("평가할 답변(Answer)", value=eval_answer, height=70, disabled=True, key="self_eval_ans_view")
    if st.button("자가 평가 실행", key="run_self_eval_btn", width="stretch"):
        if eval_mode == "grounded" and not eval_facts:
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
            if eval_res.passed:
                st.success("RAG Triad 검증 통과: 문맥 근거성·답변 관련성이 모두 충족되었습니다.")
            else:
                st.error(f"[{eval_res.failed_leg}] {eval_res.diagnosis}")

with st.sidebar:
    st.subheader("연결된 지식 베이스")
    st.write(f"- 문서: `{PDF_PATH}`")
    if st.button("대화 기록 초기화", key="clear_chat_history_btn"):
        st.session_state.messages_stage10 = []
        st.session_state.latest_rag_turn = None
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
