"""
Lesson 5: Vector Database (Storing Chunks and Retrieving Top-k
Matches).
"""

import os
import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# ====================================================================
# [15단계] 벡터 DB(Vector Database) 저장 및 Top-k 검색 (아직 LLM 답변
# 생성 전!)
# - 14단계처럼 문장이 몇 개일 때는 직접 비교해도 되지만, 수천·수만
#   개가 되면 느려집니다.
# - 벡터 DB(예: FAISS)는 벡터와 원문 텍스트를 함께 색인(Index)해 두고
#   빠르게 검색해 줍니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 14단계: 벡터 간 코사인 유사도로 의미가 비슷한 "
    "문장을 찾는 원리를 배웠음"
)
print(
    "[이번 단계] 15단계: 엑셀 데이터를 벡터 DB(FAISS)에 저장하고 "
    "상위 k개 검색하기"
)
print(
    "[다음 단계] 21단계: 검색된 문서와 LLM을 연결하는 첫 번째 'RAG "
    "파이프라인'"
)
print("=" * 60)

EXCEL_FILE_PATH = "car_prices.xlsx"
FAISS_DB_PATH = "./faiss_car_prices"

# 1. 데이터 파일 확인
if not os.path.exists(EXCEL_FILE_PATH):
    print(
        f"\n[파일 없음] '{EXCEL_FILE_PATH}' 파일을 찾을 수 없습니다."
    )
    raise SystemExit(1)

# 2. 엑셀 데이터를 자연어 문장 리스트로 변환
df = pd.read_excel(EXCEL_FILE_PATH)
if df.empty:
    print(
        f"\n[빈 데이터] '{EXCEL_FILE_PATH}' 파일에 데이터가 없습니다."
    )
    raise SystemExit(1)

texts = [
    f"{row['제조사']} {row['모델']} 가격은 "
    f"{row['가격(만원)']}만원입니다."
    for _, row in df.iterrows()
]
print(f"\n1) 엑셀 데이터 로드 완료: 총 {len(texts)}건의 차량 정보")

# 3. 임베딩 모델 준비
print("2) 임베딩 모델(BAAI/bge-m3) 로드 중...")
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True},
)

# 4. 벡터 DB(FAISS) 생성 및 로컬 폴더에 저장
# - 백업 폴더로 기존 DB를 옮겨 두었으므로, 처음 실행 시 새로 생성되는
#   과정을 직접 볼 수 있습니다.
if os.path.exists(FAISS_DB_PATH):
    print(f"3) 기존 FAISS 저장소 불러오기: {FAISS_DB_PATH}")
    # 참고: allow_dangerous_deserialization=True는 로컬에서 본인이
    # 만든 신뢰할 수 있는
    # 인덱스 파일(pickle)을 읽을 때만 사용해야 하는 안전 확인
    # 옵션입니다.
    vectorstore = FAISS.load_local(
        FAISS_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True,
    )
else:
    print(f"3) 새 FAISS 벡터 DB 생성 및 저장 중: {FAISS_DB_PATH}")
    vectorstore = FAISS.from_texts(texts, embeddings)
    vectorstore.save_local(FAISS_DB_PATH)

# 5. 검색기(Retriever)로 질문과 가장 비슷한 상위 3개(k=3) 문서만
# 찾아보기
top_k = 3
retriever = vectorstore.as_retriever(search_kwargs={"k": top_k})
sample_query = "현대 자동차 중 비싼 모델 가격 알려줘"
retrieved_docs = retriever.invoke(sample_query)

print(f"\n4) 검색 질문: '{sample_query}' (상위 {top_k}개 검색 결과)")
for rank, doc in enumerate(retrieved_docs, start=1):
    print(f"   [{rank}] {doc.page_content}")
