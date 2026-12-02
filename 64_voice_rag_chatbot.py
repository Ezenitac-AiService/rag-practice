"""Lesson 18: Voice-Enabled RAG & Wine Sommelier Web Chatbot."""

import json
import os
import re
import dotenv
import streamlit as st
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from rag_helpers.category_store import CategoryVectorStore
from rag_helpers.document_parsers import parse_uploaded_bytes
from rag_helpers.llm_provider import (
    DEFAULT_GROQ_VISION_MODEL,
    DEFAULT_OLLAMA_VISION_MODEL,
    invoke_vision_with_fallback,
    invoke_with_fallback,
)
from rag_helpers.rag_utils import (
    build_rag_prompt_template,
    format_docs_for_context,
)
from rag_helpers.tts_service import synthesize_korean_speech
from rag_helpers.wine_wiki import (
    articles_to_documents,
    load_wine_wiki_snapshot,
)

# ====================================================================
# [64단계] 최종 통합: 음성 지원 RAG + 와인 소믈리에 웹 챗봇
# - 63단계의 음성 챗봇에 44단계(다중 포맷 카테고리 RAG)와 54단계(음식
#   사진 와인 소믈리에)를
#   하나의 웹 앱으로 결합합니다.
# - 사이드바 모드 선택기("문서 카테고리 RAG" vs "와인 소믈리에")와
#   자동 음성 토글(기본 ON)을
# 통해 문서 질의응답과 멀티모달 와인 추천 결과를 텍스트와 한국어
# 음성으로 동시에 제공합니다.
# ====================================================================
dotenv.load_dotenv(".env")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
GROQ_MODEL = (
    (os.getenv("GROQ_MODEL")
    or "").strip() or "openai/gpt-oss-120b"
)
GROQ_VISION_MODEL = (
    (os.getenv("GROQ_VISION_MODEL")
    or "").strip() or DEFAULT_GROQ_VISION_MODEL
)
OLLAMA_MODEL = (
    (os.getenv("OLLAMA_MODEL")
    or "").strip() or "gemma4:e4b"
)
OLLAMA_VISION_MODEL = (
    (os.getenv("OLLAMA_VISION_MODEL")
    or "").strip() or DEFAULT_OLLAMA_VISION_MODEL
)
LLM_PROVIDER = (os.getenv("LLM_PROVIDER") or "").strip() or "auto"

CHROMA_CATEGORIES_DIR = "./chroma_db_categories"
CHROMA_WINE_DIR = "./chroma_db_wine"
WINE_COLLECTION = "wine_wiki_en"
WINE_SNAPSHOT_PATH = "data/wine_wiki_articles.json"

VISION_FOOD_PROMPT = (
    "Analyze the uploaded image and respond ONLY in valid JSON with "
    "two keys:\n"
    '{"is_food": true or false, "dish_summary": '
    '"concise Korean and English dish/beverage description '
    '"for wine pairing, or empty string if not food"}.\n'
    "Set is_food to false if the image shows non-food objects."
)


def parse_vision_food_result(raw_text: str) -> tuple[bool, str]:
    """Parse Vision JSON response into (is_food, dish_summary)."""
    match = re.search(r"\{.*\}", raw_text, flags=re.DOTALL)
    if match:
        try:
            data = json.loads(match.group(0))
            return (
                bool(data.get("is_food", False)),
                str(data.get("dish_summary", "")).strip(),
            )
        except json.JSONDecodeError:
            pass
    lowered = raw_text.lower()
    if '"is_food": false' in lowered or "not food" in lowered:
        return False, ""
    return bool(raw_text.strip()), raw_text.strip()


@st.cache_resource(
    show_spinner="다국어 임베딩과 벡터 저장소를 불러오는 중입니다...",
)
def load_shared_resources():
    """
    Load shared BAAI/bge-m3 embeddings, CategoryVectorStore, and Wine
    Wiki retriever.
    """
    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-m3",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
    category_store = CategoryVectorStore(
        CHROMA_CATEGORIES_DIR,
        embeddings,
    )
    if not category_store.list_categories():
        category_store.create_category("기본 문서")

    if os.path.exists(CHROMA_WINE_DIR):
        wine_vs = Chroma(
            collection_name=WINE_COLLECTION,
            embedding_function=embeddings,
            persist_directory=CHROMA_WINE_DIR,
        )
    else:
        articles = load_wine_wiki_snapshot(WINE_SNAPSHOT_PATH)
        docs = articles_to_documents(
            articles,
            chunk_size=700,
            chunk_overlap=50,
        )
        wine_vs = Chroma.from_documents(
            documents=docs,
            embedding=embeddings,
            collection_name=WINE_COLLECTION,
            persist_directory=CHROMA_WINE_DIR,
        )
    return category_store, wine_vs.as_retriever(
        search_kwargs={"k": 4}
    )


st.set_page_config(
    page_title="64단계: 음성 지원 RAG & 소믈리에",
    page_icon="🎙️",
    layout="centered",
    initial_sidebar_state="auto",
)
st.title("🎙️ 64단계: 음성 지원 RAG & 와인 소믈리에 챗봇")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [완성])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 63단계: 음성 지원 기본 웹 챗봇(RAG "
        "미연결)을 구현했음\n"
        "- **[이번 단계]** 64단계: 카테고리 문서 RAG + 음식 사진 "
        "와인 소믈리에 + 로컬 한국어 음성 합성 통합\n"
        "- **[완성]** 11~64단계 웹·다중포맷·멀티모달 Vision·로컬 "
        "한국어 TTS RAG 커리큘럼 완주!"
    )

category_store, wine_retriever = load_shared_resources()

if "messages_stage18" not in st.session_state:
    st.session_state.messages_stage18 = []

with st.sidebar:
    st.subheader("1. 어시스턴트 모드")
    app_mode = st.radio(
        "모드 선택",
        ["문서 카테고리 RAG", "와인 소믈리에"],
    )

    st.divider()
    st.subheader("2. 음성 출력 설정")
    auto_voice = st.toggle("자동 음성 답변 (Auto-Voice)", value=True)
    voice_name = st.selectbox(
        "목소리 스타일",
        ["M1", "M2", "F1", "F2", "F3"],
        index=0,
    )

    selected_category = None
    uploaded_photo = None

    if app_mode == "문서 카테고리 RAG":
        st.divider()
        st.subheader("3. 카테고리 문서 관리")
        new_cat = st.text_input(
            "새 카테고리",
            placeholder="예: 사내규정",
        )
        if st.button("카테고리 생성") and new_cat.strip():
            category_store.create_category(new_cat.strip())
            st.rerun()
        selected_category = st.selectbox(
            "대상 카테고리",
            category_store.list_categories(),
        )
        uploaded_docs = st.file_uploader(
            "문서 등록 (.txt, .md, .html, .pdf, .pptx, .xlsx)",
            type=["txt", "md", "html", "pdf", "pptx", "ppt", "xlsx"],
            accept_multiple_files=True,
        )
        if uploaded_docs and st.button("선택 파일 등록"):
            for fobj in uploaded_docs:
                parsed = parse_uploaded_bytes(
                    fobj.name,
                    fobj.getvalue(),
                )
                if parsed.error_message:
                    st.warning(parsed.error_message)
                else:
                    cnt = category_store.upsert_document_chunks(
                        selected_category,
                        parsed.filename,
                        parsed.chunks,
                    )
                    st.success(
                        f"`{parsed.filename}` → {cnt}개 청크 저장 "
                        f"완료"
                    )
    else:
        st.divider()
        st.subheader("3. 음식 사진 업로드 (선택)")
        uploaded_photo = st.file_uploader(
            "음식 사진 (.png, .jpg, .jpeg, .webp)",
            type=["png", "jpg", "jpeg", "webp"],
        )
        if uploaded_photo is not None:
            st.image(
                uploaded_photo,
                caption="업로드된 음식 사진",
                width="stretch",
            )

for msg in st.session_state.messages_stage18:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("audio"):
            st.audio(msg["audio"], format="audio/wav")

if user_query := st.chat_input(f"[{app_mode}] 질문을 입력하세요..."):
    st.session_state.messages_stage18.append(
        {"role": "user", "content": user_query}
    )
    with st.chat_message("user"):
        st.markdown(user_query)

    audio_bytes: bytes | None = None
    with st.chat_message("assistant"):
        try:
            reply_text = ""
            if app_mode == "문서 카테고리 RAG":
                docs = category_store.query_category(
                    selected_category,
                    user_query,
                    k=4,
                )
                if not docs:
                    reply_text = (
                        f"'{selected_category}' 카테고리에 등록된 "
                        f"문서가 없습니다. 문서를 먼저 등록해 주세요."
                    )
                    st.warning(reply_text)
                else:
                    prompt_tmpl = build_rag_prompt_template(
                        f"'{selected_category}' 카테고리 문서 문맥"
                    )
                    context_text = format_docs_for_context(docs)
                    msgs = prompt_tmpl.format_messages(
                        context=context_text,
                        question=user_query,
                    )
                    res = invoke_with_fallback(
                        msgs,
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
                    reply_text = f"{res.content}{footer}"
                    st.markdown(reply_text)
                    st.caption(
                        f"응답 제공자: {res.provider} | 모드: "
                        f"{app_mode}"
                    )
            else:
                search_query = user_query
                vision_note = ""
                non_food_refusal = False

                if uploaded_photo is not None:
                    vision_res = invoke_vision_with_fallback(
                        VISION_FOOD_PROMPT,
                        uploaded_photo.getvalue(),
                        groq_api_key=GROQ_API_KEY,
                        groq_vision_model=GROQ_VISION_MODEL,
                        ollama_vision_model=OLLAMA_VISION_MODEL,
                        provider_mode=LLM_PROVIDER,
                    )
                    is_food, dish_summary = parse_vision_food_result(
                        vision_res.content
                    )
                    if not is_food:
                        non_food_refusal = True
                    else:
                        search_query = (
                            f"{dish_summary}\n사용자 요청: "
                            f"{user_query}"
                        )
                        vision_note = (
                            f"**사진 분석 ({vision_res.provider}):** "
                            f"{dish_summary}\n\n"
                        )

                if non_food_refusal:
                    reply_text = (
                        "업로드하신 이미지에서 음식이나 음료를 찾지 "
                        "못했습니다. "
                        "음식 사진을 올려 주시면 어울리는 와인을 "
                        "추천해 드릴게요!"
                    )
                    st.warning(reply_text)
                else:
                    docs = wine_retriever.invoke(search_query)
                    prompt_tmpl = build_rag_prompt_template(
                        "다음 영문 Wine Wiki 문맥을 근거로 한국어로 "
                        "와인 페어링을 추천하세요"
                    )
                    context_text = format_docs_for_context(docs)
                    msgs = prompt_tmpl.format_messages(
                        context=context_text,
                        question=search_query,
                    )
                    res = invoke_with_fallback(
                        msgs,
                        temperature=0.1,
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
                    reply_text = f"{vision_note}{res.content}{footer}"
                    st.markdown(reply_text)
                    st.caption(
                        f"응답 제공자: {res.provider} | 모드: "
                        f"{app_mode}"
                    )

            if auto_voice and reply_text:
                try:
                    with st.spinner(
                        "로컬 한국어 음성을 합성 중입니다..."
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
        except Exception as exc:
            reply_text = f"처리 중 오류가 발생했습니다: {exc}"
            st.error(reply_text)

    st.session_state.messages_stage18.append(
        {
            "role": "assistant",
            "content": reply_text,
            "audio": audio_bytes,
        }
    )
