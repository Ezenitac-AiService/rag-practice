"""
Lesson 4: Semantic Similarity (Comparing Vectors Without Exact
Keywords).
"""

import numpy as np
from langchain_huggingface import HuggingFaceEmbeddings

# ====================================================================
# [14단계] 유사도(Similarity) 계산 - 단어가 달라도 뜻이 비슷하면 높은
# 점수!
# - 13단계에서 만든 정규화된 벡터(길이=1)끼리는 각 숫자를 곱해 더한
#   값(내적, Dot Product)이
# 바로 '코사인 유사도(Cosine Similarity, 두 방향이 얼마나 같은지 재는
# 값)'가 됩니다.
# - 1.0에 가까울수록 의미가 매우 비슷하고, 0에 가까울수록 관련이
#   적습니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 13단계: 문장을 1,024차원 숫자 벡터로 변환하는 "
    "방법을 배웠음"
)
print(
    "[이번 단계] 14단계: 질문과 후보 문장들의 코사인 유사도를 직접 "
    "계산하고 순위 매기기"
)
print(
    "[다음 단계] 15단계: 수천 개 이상의 벡터를 빠르게 저장·검색하는 "
    "'벡터 DB'"
)
print("=" * 60)

# 1. 임베딩 모델 로드
print("\n1) 임베딩 모델(BAAI/bge-m3) 준비 중...")
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True},
)

# 2. 질문(Query)과 후보 문장들(Candidates) 정의
# - 일부러 질문에 들어있는 단어('자동차', '가격')와 다른 표현('차량',
#   '금액')을 섞어 테스트합니다.
query_text = "자동차 가격이 얼마인지 궁금해요"
candidate_sentences = [
    "오늘 점심 메뉴는 김치찌개입니다.",
    "신형 차량의 출고 금액과 옵션별 비용 안내입니다.",
    "파이썬에서 리스트와 딕셔너리는 자주 쓰이는 자료형입니다.",
    "전기차 구매 시 보조금 지원 규모를 확인하세요.",
]

# 3. 질문과 후보 문장을 모두 벡터로 변환
query_vector = np.array(embeddings.embed_query(query_text))
candidate_matrix = np.array(
    embeddings.embed_documents(candidate_sentences)
)

# 4. 행렬 곱(@)으로 질문 1개와 모든 후보 문장 간의 유사도를 한 번에
# 계산
# (정규화된 벡터이므로 내적 = 코사인 유사도)
similarity_scores = candidate_matrix @ query_vector

# 5. 점수가 높은 순서대로 정렬(내림차순)하여 순위 출력
ranked_indices = np.argsort(similarity_scores)[::-1]

print(f"\n2) 질문: '{query_text}'")
print(
    "   -> 코사인 유사도 순위 결과 (단어가 똑같지 않아도 뜻이 통하면 "
    "높은 점수가 나옵니다):\n"
)

for rank, idx in enumerate(ranked_indices, start=1):
    score = float(similarity_scores[idx])
    print(
        f"   [{rank}위] 유사도={score:.4f} | 문장: "
        f"{candidate_sentences[idx]}"
    )
