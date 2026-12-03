"""
Lesson 53: Standalone Multimodal Vision Base (Pillow + Base64 + 2-Way
Vision).
"""

import base64
import io
import os
from pathlib import Path
import dotenv
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from PIL import Image

# ====================================================================
# [53단계] 멀티모달 Vision 이미지 분석 기초 (단일 파일)
# - 공용 헬퍼(rag_helpers) 없이 이미지 리사이징, Base64 변환, 2-way
#   Vision 호출을 직접 작성합니다.
# - Groq Vision API는 Base64 이미지가 4MB를 넘으면 413 오류를
#   반환하므로 크기를 먼저 줄입니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 52단계: 영문 Wine Wiki 교차언어 웹 RAG 챗봇을 "
    "완성했음"
)
print(
    "[이번 단계] 53단계: 단일 파일로 이미지 크기 조절 + Base64 변환 "
    "+ 2-way Vision 분석"
)
print(
    "[다음 단계] 54단계: 음식 사진 Vision 분석과 Wine Wiki RAG를 "
    "결합한 소믈리에 챗봇"
)
print("=" * 60)

dotenv.load_dotenv(".env")
groq_api_key = os.getenv("GROQ_API_KEY", "").strip()
groq_vision_model = (
    (os.getenv("GROQ_VISION_MODEL")
    or "").strip() or "qwen/qwen3.8-27b"
)
ollama_model = (
    (os.getenv("OLLAMA_MODEL")
    or "").strip() or "gemma4:e4b"
)

default_img = Path("data/samples/sample_food.jpg")
raw_path = input(
    f"\n1) 분석할 이미지 경로를 입력하세요 "
    f"(Enter 시 {default_img}): "
).strip()
img_path = Path(raw_path) if raw_path else default_img
if not img_path.exists():
    raise FileNotFoundError(
        f"이미지 파일을 찾을 수 없습니다: {img_path}"
    )

question = input(
    "2) 이미지에 대해 물어볼 질문 (Enter 시 기본 질문): "
).strip()
question = (
    question
    or (
        "이 이미지에 어떤 음식이 보이나요? "
        "한국어로 간단히 설명해 주세요."
    )
)

# 1. Pillow로 최대 1024px 이하로 줄이고 JPEG 압축해 Base64 4MB 제한
# 이내로 유지
# - Vision AI 모델은 이미지 파일을 직접 받는 대신, 이미지를 텍스트(문자열)로
#   부호화(Base64)한 Data URI 형식을 입력으로 받습니다.
# - thumbnail((1024, 1024)): 원본 비율을 유지하면서 가로/세로 최대 크기를
#   1024픽셀 이하로 줄여 전송 속도와 API 용량 한도를 지킵니다.
with Image.open(img_path) as img:
    rgb = img.convert("RGB")
    rgb.thumbnail((1024, 1024))
    # io.BytesIO(): 디스크에 임시 파일을 저장하지 않고 메모리(RAM) 안에
    # 가상의 파일 버퍼를 만들어 JPEG 바이트를 기록합니다.
    buf = io.BytesIO()
    rgb.save(buf, format="JPEG", quality=85)
    b64_str = base64.b64encode(buf.getvalue()).decode("ascii")
    if len(b64_str.encode("ascii")) > 4 * 1024 * 1024:
        raise ValueError(
            "Base64 인코딩된 이미지가 Groq Vision 4MB 제한을 "
            "초과했습니다."
        )

# [새 개념] 멀티모달 HumanMessage (텍스트 + image_url 동시 전달)
# - content에 단순 문자열 대신 딕셔너리 리스트를 넣어 질문과 이미지를
#   한 번에 모델에게 전달합니다.
data_uri = f"data:image/jpeg;base64,{b64_str}"
message = HumanMessage(
    content=[
        {"type": "text", "text": question},
        {"type": "image_url", "image_url": {"url": data_uri}},
    ]
)

# 2. 2-way Vision 호출 (Groq Vision 우선 -> 키 미설정/실패 시 로컬
# Ollama 폴백)
providers = ["groq", "ollama"] if groq_api_key else ["ollama"]
for provider in providers:
    try:
        if provider == "groq":
            print(
                f"\n3) 클라우드 Groq Vision({groq_vision_model}) "
                f"호출 중..."
            )
            llm = ChatGroq(
                model=groq_vision_model,
                groq_api_key=groq_api_key,
                temperature=0.2,
            )
        else:
            print(
                f"\n3) 로컬 Ollama Vision({ollama_model}) 호출 중..."
            )
            llm = ChatOllama(model=ollama_model, temperature=0.2)
        reply = llm.invoke([message])
        print(f"\n[Vision 분석 결과 ({provider})]\n{reply.content}")
        break
    except Exception as exc:
        print(f"   -> {provider} 호출 실패: {exc}")
        if provider == providers[-1]:
            print(
                "   -> 사용 가능한 Vision 모델이 없습니다. .env의 "
                "GROQ_API_KEY 또는 로컬 Ollama를 확인해 주세요."
            )
