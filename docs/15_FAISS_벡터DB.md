# 15. FAISS 벡터 DB 저장과 Top-k 검색

실습 파일: `15_vector_db.py`, 사용 자료: `car_prices.xlsx`

```mermaid
flowchart LR
    A["자동차 가격표 (car_prices.xlsx)"] --> B["행별 문장 변환 및 bge-m3 임베딩"]
    B --> C["FAISS 벡터 DB 저장 (./faiss_car_prices)"]
    D["사용자 검색 질의"] --> E["FAISS 유사도 검색 (Top-k=3)"]
    C --> E
```

## 앞 단계에서 이어받는 것

[14. 코사인 유사도 계산][r1]에서 벡터 내적으로 유사한 문장을 찾는
원리를 배웠습니다. 이제 대량의 벡터를 디스크에 저장하고 상위 `k`개만
빠르게 검색하는 <strong>벡터 DB(FAISS)</strong>를 구축합니다.

## 학습 목표

- `car_prices.xlsx` 표 데이터를 문장 형태로 변환해 `FAISS` 벡터 DB에
  저장한다.
- 저장된 `./faiss_car_prices` 폴더를 다시 불러와 `k=3` 유사도 검색을
  수행한다.

## 사전 준비

- 외부 LLM API 불필요 (로컬 CPU 실행)
- 프로젝트 루트에 `car_prices.xlsx` 존재 확인

## 개념 설명

```text
car_prices.xlsx ─▶ 문장 변환 ─▶ BAAI/bge-m3 임베딩
  ─▶ FAISS 저장(./faiss_car_prices) ─▶ Top-k 검색
```

- **벡터 DB**: 문서 임베딩을 색인(Index) 구조로 저장해 수만 건에서도
  빠르게 근접 벡터를 찾아주는 데이터베이스입니다.
- **Top-k 검색**: 질문과 가장 유사한 상위 `k`개 문서 조각만 추출하는
  검색 방식입니다.

## 단계별 실습

```bash
uv run python 15_vector_db.py
```

- **인덱스 생성**: `./faiss_car_prices` 폴더에 `index.faiss`,
  `index.pkl` 생성 확인
- **검색 결과**: 질문과 관련된 차량 행 3개가 정확히 검색되는지 확인

## 이번 단계의 한계 → 다음 단계

- **검색된 조각을 그대로 출력할 뿐 자연스러운 문장으로 답해주지
  않음**: 검색 결과 + LLM을 결합한 첫 RAG 파이프라인 완성

**다음 교안:** [21. 엑셀 표 데이터 RAG](21_엑셀표_RAG.md)

## 확인 문제와 응용 과제

1. `k=3`을 `k=1` 또는 `k=5`로 바꾸면 검색 결과가 어떻게 달라지는가?
2. `faiss_car_prices/` 폴더를 삭제하고 다시 실행하면 새로 재생성되는지
   확인하자.

## 문제 해결

- **`allow_dangerous_deserialization` 오류**: 로컬에서 직접 만든 신뢰
  가능한 파일 로드 시 `allow_dangerous_deserialization=True` 옵션 확인

[r1]: 14_코사인유사도_계산.md
