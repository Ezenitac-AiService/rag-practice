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
    "[이전 단계] 35단계: 브라우저 세션 동안만 유지되는 임시 업로드 "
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

# [실습 1] policy 컬렉션에 여러 문서(파일) 및 다중 청크 적재
upsert_by_source(
    policy_db,
    "hr_notice.txt",
    [
        "연차 휴가는 입사 1년 미만 시 월 1회 발생합니다.",
        "병가는 연간 최대 10일까지 유급으로 사용할 수 있습니다.",
    ],
)
upsert_by_source(
    policy_db,
    "expense_guide.txt",
    [
        "야근 식대는 오후 8시 이후 근무 시 최대 15,000원까지 법인카드로 결제 가능합니다.",
        "도서 구입비는 직무 관련 서적에 한해 월 5만 원 한도로 지원됩니다.",
    ],
)
policy_count = upsert_by_source(
    policy_db,
    "security_rule.txt",
    [
        "외부 반출이 금지된 사내 문서는 개인 이메일로 전송할 수 없습니다.",
    ],
)

# [실습 2] menu 컬렉션에 여러 문서(파일) 및 다중 청크 적재
upsert_by_source(
    menu_db,
    "cafe_coffee.txt",
    [
        "아메리카노는 4,500원이며 원두는 고소한 맛과 산미 중 선택 가능합니다.",
        "바닐라 라떼는 5,500원이며 수제 바닐라 빈 시럽을 사용합니다.",
    ],
)
upsert_by_source(
    menu_db,
    "cafe_bakery.txt",
    [
        "소금빵은 3,800원이며 매일 오전 10시에 갓 구워 나옵니다.",
        "초코 크루아상은 4,800원이며 아메리카노와 세트 구매 시 500원 할인됩니다.",
    ],
)
menu_count = upsert_by_source(
    menu_db,
    "cafe_event.txt",
    [
        "텀블러 지참 시 모든 제조 음료 500원 할인이 적용됩니다.",
    ],
)

print("\n1) 초기 적재 후 컬렉션별 총 청크 수:")
print(f"   policy={policy_count}개, menu={menu_count}개")

# [실습 3] 특정 파일(hr_notice.txt)만 수정하여 재적재 (부분 교체 및 멱등성 확인)
# - 다른 파일(expense_guide.txt, security_rule.txt)은 그대로 유지되고
#   hr_notice.txt의 청크 2개만 새 청크 2개로 교체되므로 총 청크 수는 5개로 유지됩니다.
policy_count_after = upsert_by_source(
    policy_db,
    "hr_notice.txt",
    [
        "수정 규정: 연차 휴가는 전자결재 시스템으로 3일 전 신청해야 합니다.",
        "수정 규정: 반차(4시간)는 오전 반차와 오후 반차로 나누어 신청할 수 있습니다.",
    ],
)

print(
    f"2) 'hr_notice.txt' 재적재 후 policy 총 청크 수: "
    f"{policy_count}개 -> {policy_count_after}개 (중복 누적 없음)"
)

# [실습 4] 컬렉션 간 검색 격리 테스트 (동일 질문으로 각각 검색 비교)
query = "아메리카노 가격이나 휴가 신청 규정을 알려줘"

policy_hits = policy_db.similarity_search(query, k=2)
print(f"\n3) 'policy' 컬렉션 한정 검색 결과 ({len(policy_hits)}건):")
for doc in policy_hits:
    print(f"   - [{doc.metadata.get('source')}] {doc.page_content}")

menu_hits = menu_db.similarity_search(query, k=2)
print(f"\n4) 'menu' 컬렉션 한정 검색 결과 ({len(menu_hits)}건):")
for doc in menu_hits:
    print(f"   - [{doc.metadata.get('source')}] {doc.page_content}")
