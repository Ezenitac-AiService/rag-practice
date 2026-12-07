"""
Lesson 53: Standalone Multimodal Vision Base (Pillow + Base64 + 2-Way
Vision).
"""

import base64
import io
import os
import time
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

# Groq 무료 등급 8,000 TPM 제한 회피용 대기 시간
# (이미지 1장 ≈ 2,300~2,600 토큰 기준, 21초 간격이면 1분당 3장 이하 유지)
GROQ_DELAY_SEC = 21

default_dir = Path("data/samples")
raw_path = input(
    f"\n1) 분석할 이미지 파일 또는 폴더 경로를 입력하세요 "
    f"(Enter 시 {default_dir} 전체): "
).strip()
target_path = Path(raw_path) if raw_path else default_dir
if not target_path.exists():
    raise FileNotFoundError(
        f"경로를 찾을 수 없습니다: {target_path}"
    )

image_exts = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif"}
if target_path.is_dir():
    img_paths = sorted(
        p
        for p in target_path.iterdir()
        if p.is_file() and p.suffix.lower() in image_exts
    )
    if not img_paths:
        raise FileNotFoundError(
            f"폴더에 이미지 파일이 없습니다: {target_path}"
        )
else:
    img_paths = [target_path]

print(f"   -> 총 {len(img_paths)}개의 이미지를 분석합니다.")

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

providers = ["groq", "ollama"] if groq_api_key else ["ollama"]

for idx, img_path in enumerate(img_paths, start=1):
    print("\n" + "-" * 60)
    print(f"[{idx}/{len(img_paths)}] 이미지 분석: {img_path}")

    with Image.open(img_path) as img:
        rgb = img.convert("RGB")
        rgb.thumbnail((1024, 1024))
        buf = io.BytesIO()
        rgb.save(buf, format="JPEG", quality=85)
        b64_str = base64.b64encode(buf.getvalue()).decode("ascii")
        if len(b64_str.encode("ascii")) > 4 * 1024 * 1024:
            raise ValueError(
                f"Base64 인코딩된 이미지가 Groq Vision 4MB 제한을 "
                f"초과했습니다: {img_path}"
            )

    data_uri = f"data:image/jpeg;base64,{b64_str}"
    message = HumanMessage(
        content=[
            {"type": "text", "text": question},
            {"type": "image_url", "image_url": {"url": data_uri}},
        ]
    )

    for provider in providers:
        try:
            if provider == "groq":
                print(
                    f"3) 클라우드 Groq Vision({groq_vision_model}) "
                    f"호출 중..."
                )
                llm = ChatGroq(
                    model=groq_vision_model,
                    groq_api_key=groq_api_key,
                    temperature=0.2,
                )
            else:
                print(
                    f"3) 로컬 Ollama Vision({ollama_model}) 호출 중..."
                )
                llm = ChatOllama(model=ollama_model, temperature=0.2)
            reply = llm.invoke([message])
            print(f"\n[Vision 분석 결과 ({provider})]\n{reply.content}")

            # 4장 이상 연속 처리 시 Groq 분당 토큰 한도(8,000 TPM) 초과 방지
            if (
                provider == "groq"
                and len(img_paths) > 3
                and idx < len(img_paths)
            ):
                print(
                    f"   -> Groq 무료 한도(TPM) 준수를 위해 "
                    f"{GROQ_DELAY_SEC}초 대기 중..."
                )
                time.sleep(GROQ_DELAY_SEC)
            break
        except Exception as exc:
            print(f"   -> {provider} 호출 실패: {exc}")
            if provider == providers[-1]:
                print(
                    "   -> 사용 가능한 Vision 모델이 없습니다. .env의 "
                    "GROQ_API_KEY 또는 로컬 Ollama를 확인해 주세요."
                )