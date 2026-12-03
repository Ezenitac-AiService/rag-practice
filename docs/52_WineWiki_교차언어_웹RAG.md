# 52. Wine Wiki 교차언어 웹 RAG

실습 파일: `52_wine_wiki_rag.py`, 사용 자료:
`data/wine_wiki_articles.json`, `./chroma_db_wine`

```mermaid
flowchart LR
    A["한국어 질문 (와인 추천)"] --> B["영구 Wine Wiki Chroma 검색 (./chroma_db_wine)"]
    B --> C["영문 근거 문서 + Wikipedia 출처 URL"]
    C --> D["2-way LLM 요약 및 한국어 번역"]
    D --> E["한국어 와인 추천 답변 + 출처 링크"]
```

## 앞 단계에서 이어받는 것

[51. 영문 위키 & 교차언어 검색 기초][r1]에서 한국어 질문으로 영문 위키
문서를 찾는 원리를 확인했습니다. 이제 `rag_helpers/wine_wiki.py`와
2-way LLM을 연결해 영문 근거를 바탕으로 **한국어로 답변하고 Wikipedia
출처 링크를 표시하는 웹 챗봇**을 완성합니다.

## 학습 목표

- 영문 Wikipedia 수집·스냅샷 갱신 버튼을 웹 UI 사이드바에 연결한다.
- 영문 검색 결과를 2-way LLM으로 요약·번역해 한국어 답변과 출처 URL을
  함께 제공한다.

## 사전 준비

- `.env` 설정 (또는 로컬 Ollama 실행)

## 개념 설명

```text
한국어 질문 ─▶ BAAI/bge-m3 ─▶ Chroma(./chroma_db_wine)
  ─▶ 영문 근거 + 출처 URL ─▶ 2-way LLM ─▶ 한국어 추천
```

## 단계별 실습

```bash
uv run streamlit run 52_wine_wiki_rag.py
```

- **교차언어 추천**: "크림 파스타에 어울리는 와인" 질문 시 영문 위키
  근거 기반 한국어 추천 확인
- **출처 링크**: 답변 하단에 참고한 영문 Wikipedia 문서 제목과 URL이
  표시되는지 확인

## 이번 단계의 한계 → 다음 단계

- **음식 이름을 사용자가 직접 글자로 입력해야 함**: 음식 사진을
  입력받아 분석하는 멀티모달 Vision 기초 학습

**다음 교안:** [53. 멀티모달 Vision 기초](53_멀티모달_Vision_기초.md)

## 확인 문제와 응용 과제

1. 사이드바에서 Wine Wiki 스냅샷 재수집/재색인 버튼이 오프라인에서도
   기존 스냅샷으로 안전하게 동작하는지 확인하자.

## 문제 해결

- **영문으로만 답변함**: 시스템 프롬프트의 한국어 답변 지시 및
  `GROQ_MODEL`/`OLLAMA_MODEL` 설정 확인

[r1]: 51_영문위키_교차언어_기초.md
