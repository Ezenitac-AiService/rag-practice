# 21. 엑셀 표 데이터 RAG (캡스톤 1)

실습 파일: `21_tabular_rag.py`, 사용 자료: `car_prices.xlsx`,
`./faiss_car_prices`

```mermaid
flowchart LR
    A["사용자 질문"] --> C["Top-k 차량 정보 검색"]
    B["FAISS 벡터 DB (15단계 ./faiss_car_prices)"] --> C
    C --> D["근거 문맥 + 프롬프트 조립"]
    D --> E["공용 2-way LLM (rag_helpers)"]
    E --> F["근거 기반 답변 (범위 밖 거절)"]
```

## 앞 단계에서 이어받는 것

[15. FAISS 벡터 DB][r1]에서 `car_prices.xlsx`를 벡터 DB로
저장했습니다. 이제 11단계의 2-way LLM과 15단계의 FAISS를 결합하고,
재사용을 위해 공용 모듈(`rag_helpers/`)을 도입합니다.

## 학습 목표

- 검색(Retrieval) 결과와 프롬프트 템플릿, 2-way
  LLM(`rag_helpers.llm_provider`)을 연결해 첫 RAG 파이프라인을
  완성한다.
- 표에 없는 범위 밖 질문(예: 사과 가격)을 안전하게 거절하도록 프롬프트
  근거 제한을 적용한다.

## 사전 준비

- `.env` 설정 (또는 로컬 Ollama 실행)

## 개념 설명

```text
질문 ─▶ FAISS(Top-k 검색) ─▶ 문맥(Context) 조립
  ─▶ [프롬프트 + 2-way LLM] ─▶ 근거 기반 답변
```

- **모듈화(`rag_helpers/`)**: 11단계에서 파일 내부에 직접 썼던 2-way
  LLM 폴백 코드를 공용 헬퍼(`invoke_with_fallback`)로 분리해
  재사용합니다.
- **근거 기반 거절**: "주어진 문맥에 없는 내용은 모른다고 답하라"는
  지시로 환각을 방지합니다.

## 단계별 실습

```bash
uv run python 21_tabular_rag.py
```

- **저장소 재사용**: `./faiss_car_prices` 존재 시 재사용, 없으면 자동
  생성 확인
- **정상 질문**: 엑셀에 있는 차량 가격 질문에 정확한 수치로 답하는지
  확인
- **숫자 표기 차이 안내**: 엑셀 원본에는 `4086000`처럼 쉼표 없이 저장되어 있지만, LLM은 읽기 쉽게 `4,086,000만원`처럼 천 단위 쉼표를 넣어 답할 수 있습니다. 형식이 달라도 동일한 근거 수치입니다.
- **범위 밖 거절**: 표에 없는 질문에 지어내지 않고 거절하는지 확인

## 이번 단계의 한계 → 다음 단계

- **정형(표) 데이터 1건씩만 다룸**: 수백 페이지 비정형 PDF 문서를
  대상으로 대화형 Q&A 구축

**다음 교안:** [22. 기본 PDF RAG](22_기본_PDF_RAG.md)

## 확인 문제와 응용 과제

1. `rag_helpers/rag_utils.py`의 `format_car_price_rows`가 엑셀 행을
   어떤 문자열로 바꾸는지 확인해 보자.
2. 검색 개수 `k`를 줄이거나 늘렸을 때 답변 정확도가 어떻게 달라지는가?

## 문제 해결

- **429 Rate Limit 발생**: `invoke_with_fallback`이 자동으로 Ollama
  폴백을 수행하는지 확인

[r1]: 15_FAISS_벡터DB.md
