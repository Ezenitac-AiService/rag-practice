"""Lesson 3: Text Embedding (Converting Text into Numeric Vectors)."""

import numpy as np
from langchain_huggingface import HuggingFaceEmbeddings

# ====================================================================
# [13단계] 임베딩(Embedding) - 글자를 의미가 담긴 숫자 배열(벡터)로
# 변환하기
# - 컴퓨터는 글자의 '뜻'을 직접 비교하지 못하고 숫자만 계산할 수
#   있습니다.
# - 임베딩 모델은 문장의 의미를 수백~수천 개의 숫자 리스트(벡터,
#   Vector)로 바꿔 줍니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 12단계: 긴 PDF 문서를 적절한 크기의 텍스트 청크로 "
    "나누었음"
)
print(
    "[이번 단계] 13단계: 텍스트를 의미가 담긴 숫자 벡터로 변환하는 "
    "'임베딩' 이해하기"
)
print(
    "[다음 단계] 14단계: 숫자 벡터 사이의 거리로 의미 비슷함을 재는 "
    "'유사도 계산'"
)
print("=" * 60)

# 1. 로컬 CPU에서 무료로 동작하는 다국어 임베딩 모델(BAAI/bge-m3) 준비
# - normalize_embeddings=True: 벡터의 길이(노름, L2 Norm)를 1.0으로
#   맞춰 주어
# 이후 14단계에서 유사도를 훨씬 간단하고 정확하게 계산할 수 있습니다.
print(
    "\n1) BAAI/bge-m3 임베딩 모델 로드 중 (최초 실행 시 다운로드에 "
    "시간이 걸릴 수 있습니다)..."
)
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True},
)

# 2. 비교해 볼 짧은 한국어·영어 문장 준비
sample_sentences = [
    "오늘 서울의 날씨가 매우 맑고 화창합니다.",
    "자동차 가격과 할부 조건을 알고 싶습니다.",
    "Electronic government website UI/UX guidelines",
]

print(
    "\n2) 문장을 숫자 벡터로 변환하여 차원(길이)과 앞부분 값 확인하기"
)
vectors = embeddings.embed_documents(sample_sentences)

pairs = zip(sample_sentences, vectors)
for index, (sentence, vector) in enumerate(pairs, start=1):
    vector_array = np.array(vector)
    l2_norm = float(np.linalg.norm(vector_array))
    preview_numbers = [
        round(float(val), 4) for val in vector_array[:6]
    ]
    print(f"\n   [문장 {index}] {sentence}")
    print(f"   - 벡터 차원(숫자 개수): {len(vector)}차원")
    print(f"   - 앞 6개 숫자 미리보기: {preview_numbers}")
    print(
        f"   - 벡터 길이(L2 Norm): {l2_norm:.4f} (정규화되어 약 1.0)"
    )
