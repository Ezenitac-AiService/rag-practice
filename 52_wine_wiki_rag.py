"""
Lesson 14: English Wine Wiki Collection & Cross-Lingual RAG Chatbot.
"""

import os
import dotenv
import streamlit as st
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from rag_helpers.llm_provider import invoke_with_fallback
from rag_helpers.rag_utils import (
    build_wine_pairing_prompt_template,
    format_docs_for_context,
)
from rag_helpers.wine_wiki import (
    DEFAULT_WINE_TOPICS,
    articles_to_documents,
    collect_wine_wiki_articles,
    ensure_wine_vectorstore_populated,
    load_wine_wiki_snapshot,
)

# ====================================================================
# [52단계] 영문 Wine Wiki 수집 + 한→영 교차언어(Cross-Lingual) RAG
# - 한국어로 질문("스테이크에 어울리는 와인은?")해도 BAAI/bge-m3
#   다국어 임베딩이
# 영문 Wikipedia 와인 문서에서 알맞은 페어링 근거를 찾아 한국어로
# 답변합니다.
# - 오프라인 수업 안정성을 위해 저장소의 로컬
#   스냅샷(data/wine_wiki_articles.json)을 우선
# 사용하며, 사이드바 버튼으로 실제 Wikipedia API 재수집도 체험할 수
# 있습니다.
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

WINE_SNAPSHOT_PATH = "data/wine_wiki_articles.json"
CHROMA_WINE_DIR = "./chroma_db_wine"
WINE_COLLECTION = "wine_wiki_en"


@st.cache_resource(
    show_spinner=(
        "다국어 임베딩과 Wine Wiki 벡터 저장소를 불러오는 중입니다..."
    ),
)
def load_wine_retriever():
    """
    Load or build the Chroma retriever from the local Wine Wiki
    snapshot.
    """
    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-m3",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
    vectorstore = Chroma(
        collection_name=WINE_COLLECTION,
        embedding_function=embeddings,
        persist_directory=CHROMA_WINE_DIR,
    )
    ensure_wine_vectorstore_populated(vectorstore, WINE_SNAPSHOT_PATH)
    return vectorstore.as_retriever(search_kwargs={"k": 4})


def refresh_wine_chroma(articles: list[dict[str, str]]) -> None:
    """Replace vectors in ./chroma_db_wine without rmtree locks."""
    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-m3",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
    docs = articles_to_documents(
        articles,
        chunk_size=700,
        chunk_overlap=50,
    )
    vs = Chroma(
        collection_name=WINE_COLLECTION,
        embedding_function=embeddings,
        persist_directory=CHROMA_WINE_DIR,
    )
    existing_ids = vs.get().get("ids", [])
    # [새 개념 1] load_wine_retriever.clear() 캐시 무효화
    # - 33_streamlit_rag_chatbot.py의 @st.cache_resource로 묶인 검색기는
    #   메모리에 남아 있으므로, 새 문서를 수집·갱신한 직후에는 .clear()를
    #   호출해 캐시를 비워야 다음 질의부터 최신 벡터가 반영됩니다.
    if existing_ids:
        vs.delete(ids=existing_ids)
    if docs:
        vs.add_documents(docs)
    load_wine_retriever.clear()


st.set_page_config(
    page_title="52단계: Wine Wiki 교차언어 RAG",
    page_icon="🍷",
    layout="centered",
    initial_sidebar_state="auto",
)
st.title("🍷 52단계: 영문 Wine Wiki 수집 & 교차언어 RAG")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 51단계: 단일 파일로 영문 위키 스냅샷 로드 "
        "및 한→영 교차언어 검색을 확인했음\n"
        "- **[이번 단계]** 52단계: 영문 Wikipedia 와인 지식을 "
        "수집·색인하고 한국어로 교차언어 검색 수행\n"
        "- **[다음 단계]** 53단계: 음식 이름을 직접 입력하는 대신 "
        "음식 사진을 올리면 Vision AI가 분석해 와인을 추천"
    )

with st.sidebar:
    st.subheader("Wine Wiki 데이터 관리")
    saved_count = (
        len(load_wine_wiki_snapshot(WINE_SNAPSHOT_PATH))
        if os.path.exists(WINE_SNAPSHOT_PATH)
        else 0
    )
    st.caption(f"현재 저장: {saved_count}건 (`{WINE_SNAPSHOT_PATH}`)")
    # [새 개념 2] st.slider와 st.radio 위젯
    # - st.slider: 최소~최대 범위 안에서 숫자를 드래그해 고르는 슬라이더.
    # - st.radio: 여러 선택지 중 1개를 동그라미 버튼으로 고르는 위젯.
    #   (웹 채팅 기본 구조는 32_streamlit_chatbot.py,
    #    Wikipedia 수집 원리는 51_wine_wiki_base.py 참고)
    collect_limit = st.slider(
        "수집할 주제 수",
        min_value=1,
        max_value=len(DEFAULT_WINE_TOPICS),
        value=len(DEFAULT_WINE_TOPICS),
    )
    mode_labels = {
        "기존 건너뛰기": "skip_existing",
        "변경된 문서만 재수집": "changed_only",
        "전체 재수집": "overwrite",
    }
    mode_choice = st.radio(
        "수집 방식",
        list(mode_labels.keys()),
        index=0,
    )
    if st.button("Wikipedia 문서 수집 실행", width="stretch"):
        try:
            # with st.spinner(...): 작업이 끝날 때까지 빙글빙글 도는
            # 진행 표시(로딩 스피너)를 보여줍니다.
            with st.spinner(
                "영문 Wikipedia 문서를 확인·수집 중입니다..."
            ):
                summary = collect_wine_wiki_articles(
                    WINE_SNAPSHOT_PATH,
                    limit=collect_limit,
                    mode=mode_labels[mode_choice],
                )
                changed = (
                    summary.fetched_count + summary.updated_count
                )
                if changed > 0:
                    refresh_wine_chroma(summary.articles)
            st.success(
                f"신규 {summary.fetched_count}건 · "
                f"갱신 {summary.updated_count}건 · "
                f"건너뜀 {summary.skipped_count}건 "
                f"(총 {len(summary.articles)}건)"
            )
        except Exception as exc:
            st.warning(
                f"온라인 수집 실패(기존 로컬 스냅샷 사용 가능): {exc}"
            )

retriever = load_wine_retriever()
prompt_template = build_wine_pairing_prompt_template()

if "messages_stage14" not in st.session_state:
    st.session_state.messages_stage14 = []

for msg in st.session_state.messages_stage14:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if query := st.chat_input(
    "한국어로 음식이나 와인을 물어보세요 "
    "(예: 스테이크와 어울리는 와인은?)"
):
    st.session_state.messages_stage14.append(
        {"role": "user", "content": query}
    )
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        try:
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
            titles = sorted({
                str(d.metadata.get("source", ""))
                for d in docs if d.metadata.get("source")
            })
            footer = (
                "\n\n**참고 Wine Wiki:** "
                + ", ".join(f"`{t}`" for t in titles)
                if titles else ""
            )
            reply = f"{result.content}{footer}"
            if result.fallback_used and result.fallback_reason:
                st.caption(f"폴백 안내: {result.fallback_reason}")
            st.markdown(reply)
            st.caption(f"응답 제공자: {result.provider}")
        except Exception as exc:
            reply = f"Wine Wiki 질의 중 오류가 발생했습니다: {exc}"
            st.error(reply)

    st.session_state.messages_stage14.append(
        {"role": "assistant", "content": reply}
    )
