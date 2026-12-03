# 42. 카테고리 영구 RAG 챗봇

실습 파일: `42_category_rag_chatbot.py`, 저장 경로:
`./chroma_db_categories`

```mermaid
flowchart LR
    A["사이드바 카테고리 생성 및 선택"] --> B["CategoryVectorStore 영구 저장 (./chroma_db_categories)"]
    C["사용자 질문"] --> D["선택된 카테고리 컬렉션 한정 검색"]
    B --> D
    D --> E["2-way LLM 답변 (타 카테고리 섞임 방지)"]
```

## 앞 단계에서 이어받는 것

[41. 영구 카테고리 컬렉션 기초][r1]에서 익힌 컬렉션 분리·중복 교체
원리를 `rag_helpers/category_store.py`(`CategoryVectorStore`)로
모듈화하고 웹 UI에 연결합니다.

## 학습 목표

- 웹 UI에서 새 카테고리를 생성하고, 카테고리를 선택해 문서를 영구
  저장한다.
- 선택한 카테고리 범위 안에서만 검색·답변하는 격리 동작을 확인한다.

## 사전 준비

- `.env` 설정 (또는 로컬 Ollama 실행)

## 개념 설명

```text
카테고리 생성/선택 ─▶ CategoryVectorStore(chroma_db_categories/)
  ─▶ 선택 카테고리 한정 검색 ─▶ 답변
```

- **영구 저장(`chroma_db_categories/`)**: 브라우저를 새로고침하거나
  앱을 재시작해도 카테고리와 문서가 유지됩니다.

## 단계별 실습

```bash
uv run streamlit run 42_category_rag_chatbot.py
```

- **영구 유지**: 카테고리 생성 후 앱을 재실행해도 목록이 그대로
  남아있는지 확인
- **재업로드 교체**: 같은 이름의 수정된 파일을 다시 올렸을 때 최신
  내용으로 답하는지 확인

## 이번 단계의 한계 → 다음 단계

- **아직 제한된 문서 포맷만 다룸**: `.txt`, `.md`, `.html`, `.pptx`,
  `.xlsx`, `.pdf` 직접 파싱 기초 학습

**다음 교안:** [43. 일반 텍스트(.txt)·마크다운(.md) 파싱 기초](43_텍스트_마크다운_파싱기초.md)

## 확인 문제와 응용 과제

1. 카테고리 A에 인사 규정, 카테고리 B에 카페 메뉴를 올린 뒤 A를
   선택하고 메뉴를 물어보면 어떻게 답하는가?

## 문제 해결

- **한글 카테고리명 오류**: `CategoryVectorStore`가 Chroma 컬렉션명
  규칙에 맞게 안전한 내부 이름으로 자동 변환함

[r1]: 41_영구_카테고리_컬렉션_기초.md
