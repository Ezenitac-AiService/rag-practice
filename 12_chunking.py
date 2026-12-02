"""
Lesson 2: Document Loading & Chunking (Splitting Long Documents).
"""

import os
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# ====================================================================
# [12단계] 문서 로딩(Document Loading) 및 청킹(Chunking)
# - PDF처럼 긴 문서를 한 번에 AI에게 주면 글자 수 제한과 비용 문제가
#   생깁니다.
# - 문서를 작은 조각(Chunk, 청크)으로 나누는 과정이 RAG의 첫 번째
#   데이터 준비 단계입니다.
# ====================================================================
print("=" * 60)
print("[이전 단계] 11단계: LLM은 외부 문서를 직접 알지 못함을 확인함")
print(
    "[이번 단계] 12단계: PDF 문서를 불러와 겹침(Overlap)이 있는 작은 "
    "청크로 나누기"
)
print(
    "[다음 단계] 13단계: 글자를 컴퓨터가 계산할 수 있는 숫자(벡터)로 "
    "바꾸는 '임베딩'"
)
print("=" * 60)

PDF_FILE_PATH = "전자정부웹사이트UIUX가이드라인.pdf"

# 1. 원본 PDF 파일 존재 여부 확인 (초급자가 이해하기 쉬운 안내 출력)
if not os.path.exists(PDF_FILE_PATH):
    print(f"\n[파일 없음] '{PDF_FILE_PATH}' 파일을 찾을 수 없습니다.")
    print("   -> 프로젝트 폴더에 PDF 파일이 있는지 확인해 주세요.")
    raise SystemExit(1)

# 2. PDF 문서 불러오기 (PyMuPDFLoader 사용)
# - loader.load()는 PDF의 각 페이지를 하나의 Document 객체 리스트로
#   읽어옵니다.
print(f"\n1) PDF 문서 로딩 중: {PDF_FILE_PATH}")
loader = PyMuPDFLoader(PDF_FILE_PATH)
raw_documents = loader.load()

if not raw_documents:
    print("[빈 문서] PDF에서 읽을 수 있는 페이지가 없습니다.")
    raise SystemExit(1)

print(f"   - 불러온 총 페이지 수: {len(raw_documents)}페이지")

# 3. 텍스트 분할기(Text Splitter) 설정
# - chunk_size=700: 한 조각(청크)의 최대 글자 수를 약 700자로
#   제한합니다.
# - chunk_overlap=50: 앞뒤 청크가 50자씩 겹치게 잘라 문맥이 중간에
#   끊기는 것을 줄입니다.
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=700,
    chunk_overlap=50,
)

# 4. 문서 분할 및 공백만 있는 빈 청크 제거
all_chunks = text_splitter.split_documents(raw_documents)
valid_chunks = [
    chunk for chunk in all_chunks if chunk.page_content.strip()
]

if not valid_chunks:
    print("[빈 청크] 분할된 텍스트 내용이 비어 있습니다.")
    raise SystemExit(1)

print(f"\n2) 청킹 결과 요약")
print(f"   - 공백 제거 전 청크 수: {len(all_chunks)}개")
print(f"   - 유효한 최종 청크 수: {len(valid_chunks)}개")

# 5. 앞부분 청크 2개를 직접 출력해 기본 크기 확인하기
print("\n3) 생성된 청크 미리보기 (앞 2개)")
for index, chunk in enumerate(valid_chunks[:2], start=1):
    page_num = chunk.metadata.get("page", "알 수 없음")
    preview = chunk.page_content.replace("\n", " ")[:200]
    print(
        f"\n   [청크 {index}] (원본 페이지: {page_num}, 길이: "
        f"{len(chunk.page_content)}자)"
    )
    print(f"   내용 미리보기: {preview}...")

# 6. 실제 겹침(Overlap) 확인하기
# - 앞쪽 페이지들은 700자보다 짧아 1청크로 끝나므로 겹침이 없습니다.
# - 700자를 넘어 실제로 2개 이상으로 쪼개진 같은 페이지의 인접 청크
#   쌍을 찾아 비교합니다.
print(
    "\n4) 실제 겹침(Overlap) 구간 확인 (700자를 넘어 분할된 동일 "
    "페이지 청크)"
)
for i in range(len(valid_chunks) - 1):
    prev_chunk, next_chunk = valid_chunks[i], valid_chunks[i + 1]
    prev_p = prev_chunk.metadata.get("page")
    next_p = next_chunk.metadata.get("page")
    if prev_p == next_p:
        page_num = prev_chunk.metadata.get("page")
        prev_tail = prev_chunk.page_content[-80:].replace("\n", " ")
        next_head = next_chunk.page_content[:80].replace("\n", " ")
        print(
            f"\n   [청크 {i + 1} ↔ 청크 {i + 2}] (같은 원본 페이지: "
            f"{page_num})"
        )
        print(f"   - 앞 청크 끝부분: ...{prev_tail}")
        print(f"   - 뒤 청크 앞부분: {next_head}...")
        break
