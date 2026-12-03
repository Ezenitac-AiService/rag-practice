# 33. Streamlit PDF RAG 챗봇

실습 파일: `33_streamlit_rag_chatbot.py`, 사용 자료:
`전자정부웹사이트UIUX가이드라인.pdf` (`./chroma_db_modern`)

```mermaid
flowchart LR
    A["사전 구축 Chroma DB (23단계 ./chroma_db_modern)"] --> B["@st.cache_resource 1회 로드"]
    C["웹 사용자 질문"] --> D["관련 문서 청크 검색"]
    B --> D
    D --> E["2-way LLM (근거 기반 프롬프트)"]
    E --> F["웹 답변 및 출처 표시"]
```

## 앞 단계에서 이어받는 것

[32. Streamlit 기본 웹 챗봇][r1]은 일반 대화만 가능했습니다. 이제
`23`단계에서 만든 현대적 마크다운 PDF 벡터
저장소(`./chroma_db_modern`)를 웹 챗봇에 연결합니다.

## 학습 목표

- `@st.cache_resource`로 임베딩 모델과 Chroma DB를 1회만 로드한다.
- 검색된 근거 출처를 답변과 함께 표시하고, 문서 범위 밖 질문은
  거절한다.

## 사전 준비

- `.env` 설정 (또는 로컬 Ollama 실행)

## 개념 설명

```text
질문 ─▶ @st.cache_resource Chroma 검색 ─▶ 근거 문맥 + 프롬프트
  ─▶ 2-way LLM ─▶ 답변 + 출처
```

- **`@st.cache_resource`**: 수 GB에 달하는 임베딩 모델을 매 질문마다
  다시 로드하지 않도록 메모리에 1회만 고정합니다.

## 단계별 실습

```bash
uv run streamlit run 33_streamlit_rag_chatbot.py
```

- **캐싱 속도**: 첫 질문 이후 두 번째 질문부터 응답 대기 시간이 크게
  줄어드는지 확인
- **출처 표기**: 답변 아래 근거 문서/헤더 출처가 표시되는지 확인

## 이번 단계의 한계 → 다음 단계

- **코드에 고정된 PDF 1개만 검색할 수 있음**: 사용자가 브라우저에서
  직접 문서를 업로드해 질의

**다음 교안:** [34. Streamlit 파일 업로드 및 서버 저장 기초](34_Streamlit_파일업로드_저장기초.md)

## 확인 문제와 응용 과제

1. 문서에 전혀 없는 내용(예: 오늘 점심 메뉴)을 질문했을 때 안전하게
   거절하는지 확인해 보자.

## 문제 해결

- **`./chroma_db_modern`이 없음**: 최초 실행 시 자동 생성되거나
  `24_modern_pdf_rag.py`를 먼저 실행

[r1]: 32_Streamlit_기본_웹챗봇.md
