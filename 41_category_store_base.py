"""
Lesson 41: Standalone Persistent Category Vector Collection Base
(Chroma).
"""

from pathlib import Path
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

# ====================================================================
# [41단계] 영구 카테고리(컬렉션) 벡터 저장소 기초 (단일 파일)
# - 공용 헬퍼(category_store.py) 없이 Chroma 컬렉션 생성·격리·중복
#   방지를 직접 구현합니다.
# - 42단계 웹 앱의 실제 카테고리를 오염시키지 않도록 별도 데모
#   폴더(chroma_db_category_base)를 씁니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 34단계: 브라우저 세션 동안만 유지되는 임시 업로드 "
    "RAG를 구현했음"
)
print(
    "[이번 단계] 41단계: 단일 파일로 카테고리별 Chroma 컬렉션 "
    "분리·중복 교체 원리 체험"
)
print(
    "[다음 단계] 42단계: 웹 UI에서 카테고리를 생성·선택하는 영구 RAG "
    "챗봇"
)
print("=" * 60)

DEMO_DB_DIR = Path("./chroma_db_category_base")
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    encode_kwargs={"normalize_embeddings": True},
)

# 1. 서로 다른 두 개의 영구 컬렉션("policy", "menu") 열기
policy_db = Chroma(
    collection_name="policy",
    persist_directory=str(DEMO_DB_DIR),
    embedding_function=embeddings,
)
menu_db = Chroma(
    collection_name="menu",
    persist_directory=str(DEMO_DB_DIR),
    embedding_function=embeddings,
)

# 2. 동일 파일명 재업로드 시 중복을 막기 위해 기존 source를 먼저
# 삭제한 뒤 새 청크를 추가합니다.
# - 멱등성(Idempotency): 같은 파일을 여러 번 다시 올려도 데이터가
#   중복 누적되지 않고 항상 최신 상태 1벌만 유지되는 성질입니다.
def upsert_by_source(
    db: Chroma, source_name: str, texts: list[str]
) -> int:
    """
    Replace existing chunks for source_name so repeated runs stay
    idempotent.
    """
    # where={"source": source_name}: 메타데이터 필터 조건에 맞는 기존
    # 조각만 골라 삭제한 뒤, 리스트 컴프리헨션으로 새 Document 목록을
    # 만들어 다시 저장합니다.
    db.delete(where={"source": source_name})
    docs = [
        Document(page_content=t, metadata={"source": source_name})
        for t in texts
    ]
    db.add_documents(docs)
    return db._collection.count()

policy_count = upsert_by_source(
    policy_db,
    "hr_notice.txt",
    ["연차 휴가는 입사 1년 미만 시 월 1회 발생합니다."],
)
menu_count = upsert_by_source(
    menu_db,
    "cafe_menu.txt",
    ["오늘의 특선 메뉴는 아메리카노와 바닐라 라떼입니다."],
)

# 같은 파일명으로 내용을 수정해 재적재해도 문서 수가 늘어나지 않고
# 교체됩니다.
policy_count_after = upsert_by_source(
    policy_db,
    "hr_notice.txt",
    ["수정 규정: 연차 휴가는 전자결재 시스템으로 3일 전 신청합니다."],
)

print(
    f"\n1) 컬렉션별 저장 청크 수: policy={policy_count} -> 재적재 후 "
    f"{policy_count_after}, menu={menu_count}"
)

# 3. policy 컬렉션에서만 검색하면 menu 컬렉션 문서가 섞여 나오지
# 않습니다.
query = "아메리카노 가격이나 휴가 신청 규정을 알려줘"
hits = policy_db.similarity_search(query, k=2)
print(f"\n2) 'policy' 컬렉션 한정 검색 결과 ({len(hits)}건):")
for doc in hits:
    print(f"   - [{doc.metadata.get('source')}] {doc.page_content}")
