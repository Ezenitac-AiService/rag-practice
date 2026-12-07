"""Lesson 15: Food-Photo Vision + Wine Wiki RAG Sommelier Chatbot."""

import json
import os
import re
import dotenv
import streamlit as st
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from rag_helpers.llm_provider import (
    DEFAULT_GROQ_VISION_MODEL,
    DEFAULT_OLLAMA_VISION_MODEL,
    invoke_vision_with_fallback,
    invoke_with_fallback,
)
from rag_helpers.rag_utils import (
    build_wine_pairing_prompt_template,
    format_docs_for_context,
)
from rag_helpers.wine_wiki import (
    ensure_wine_vectorstore_populated,
)

# ====================================================================
# [54단계] 음식 사진 Vision 분석 + Wine Wiki 소믈리에 챗봇
# - 52단계에서는 사용자가 음식 설명을 직접 텍스트로 입력해야 했습니다.
# - 이번 단계에서는 음식 사진을 올리면 2-way Vision(Groq qwen3.8-27b /
#   Ollama gemma4:e4b)이
# 음식 여부를 먼저 판별한 뒤, 음식이 맞으면 Wine Wiki에서 어울리는
# 와인을 검색해 추천합니다.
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

WINE_SNAPSHOT_PATH = "data/wine_wiki_articles.json"
CHROMA_WINE_DIR = "./chroma_db_wine"
WINE_COLLECTION = "wine_wiki_en"

# "업로드된 이미지를 분석하여, 다음 두 개의 키를 포함하는 유효한 JSON 형식으로만 응답하세요:\n"
# '{"is_food": true 또는 false, "dish_summary": '
# '"와인 페어링을 고려한 음식/음료에 대한 간결한 한국어 및 영어 설명 '
# '(음식이 아닌 경우 빈 문자열)"}.\n'
# "이미지에 음식과 관련 없는 객체(노트북, 풍경, 문서, 스크린샷 등)가 포함된 경우, is_food를 false로 설정하세요."
VISION_FOOD_PROMPT = (
    "Analyze the uploaded image and respond ONLY in valid JSON with "
    "two keys:\n"
    '{"is_food": true or false, "dish_summary": '
    '"concise Korean and English dish/beverage description '
    '"for wine pairing, or empty string if not food"}.\n'
    "Set is_food to false if the image shows non-food objects "
    "(laptops, landscapes, documents, screenshots, etc.)."
)



def parse_vision_food_result(raw_text: str) -> tuple[bool, str]:
    """Parse Vision JSON response into (is_food, dish_summary)."""
    match = re.search(r"\{.*\}", raw_text, flags=re.DOTALL)
    if match:
        try:
            data = json.loads(match.group(0))
            is_food = bool(data.get("is_food", False))
            dish_summary = str(data.get("dish_summary", "")).strip()
            return is_food, dish_summary
        except json.JSONDecodeError:
            pass
    # JSON 파싱에 실패한 경우 보수적으로 음식 아님으로 처리하지 않고
    # 텍스트를 확인합니다.
    lowered = raw_text.lower()
    if '"is_food": false' in lowered or "not food" in lowered:
        return False, ""
    return bool(raw_text.strip()), raw_text.strip()


@st.cache_resource(
    show_spinner=(
        "임베딩 모델과 Wine Wiki 벡터 저장소를 불러오는 중입니다..."
    ),
)
def load_wine_retriever():
    """Load or build Wine Wiki Chroma retriever."""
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


st.set_page_config(
    page_title="54단계: AI 와인 소믈리에",
    page_icon="🍽️",
    layout="centered",
    initial_sidebar_state="auto",
)
st.title("🍽️ 54단계: 음식 사진 Vision + Wine Wiki 소믈리에")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 53단계: 단일 파일로 이미지 크기 "
        "조절·Base64 변환·2-way Vision 분석을 확인했음\n"
        "- **[이번 단계]** 54단계: 음식 사진 Vision 분석(비음식 "
        "이미지 거절 포함) + Wine Wiki 페어링 추천\n"
        "- **[다음 단계]** 61단계: 텍스트 답변을 로컬 한국어 TTS "
        "음성으로 합성하는 기능 학습"
    )

retriever = load_wine_retriever()
prompt_template = build_wine_pairing_prompt_template()

if "messages_stage15" not in st.session_state:
    st.session_state.messages_stage15 = []

with st.sidebar:
    st.subheader("음식 사진 업로드")
    # 이미지 업로드/리사이즈·Base64 원리는 53_vision_base.py,
    # Wine Wiki 검색 구조는 52_wine_wiki_rag.py 참고.
    uploaded_photo = st.file_uploader(
        "음식 사진을 선택하세요 (.png, .jpg, .jpeg, .webp)",
        type=["png", "jpg", "jpeg", "webp"],
    )
    if uploaded_photo is not None:
        # [새 개념 1] st.image(): 업로드한 사진 파일을 사이드바에 미리
        # 그려서 사용자가 올바른 이미지를 올렸는지 눈으로 확인하게 합니다.
        st.image(
            uploaded_photo,
            caption="업로드된 사진",
            width="stretch",
        )

for msg in st.session_state.messages_stage15:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if user_text := st.chat_input(
    "사진과 함께 질문하거나 와인 질문을 입력하세요..."
):
    st.session_state.messages_stage15.append(
        {"role": "user", "content": user_text}
    )
    with st.chat_message("user"):
        st.markdown(user_text)

    with st.chat_message("assistant"):
        try:
            search_query = user_text
            vision_note = ""
            non_food_refusal = False

            if uploaded_photo is not None:
                # [새 개념 2] 2단계 결합 (Vision 음식 인식 -> Wine Wiki 검색)
                # - 먼저 사진이 음식인지 판별(비음식이면 거절)하고, 음식이면
                #   인식된 요리명·특징을 검색어에 합쳐 와인 지식을 찾습니다.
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
                        f"{dish_summary}\n사용자 요청: {user_text}"
                    )
                    vision_note = (
                        f"**사진 분석 결과 "
                        f"({vision_res.provider}):** "
                        f"{dish_summary}\n\n"
                    )

            if non_food_refusal:
                reply = (
                    "업로드하신 이미지에서 음식이나 음료를 찾지 "
                    "못했습니다. "
                    "스테이크, 파스타, 해산물 등 음식 사진을 올려 "
                    "주시면 어울리는 와인을 추천해 드릴게요!"
                )
                st.warning(reply)
            else:
                docs = retriever.invoke(search_query)
                context_text = format_docs_for_context(docs)
                prompt_messages = prompt_template.format_messages(
                    context=context_text,
                    question=search_query,
                )
                rag_res = invoke_with_fallback(
                    prompt_messages,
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
                reply = f"{vision_note}{rag_res.content}{footer}"
                if rag_res.fallback_used and rag_res.fallback_reason:
                    st.caption(
                        f"폴백 안내: {rag_res.fallback_reason}"
                    )
                st.markdown(reply)
                st.caption(f"응답 제공자: {rag_res.provider}")
        except Exception as exc:
            reply = (
                f"와인 소믈리에 처리 중 오류가 발생했습니다: {exc}"
            )
            st.error(reply)

    st.session_state.messages_stage15.append(
        {"role": "assistant", "content": reply}
    )
