# 64. 음성 지원 통합 RAG + 와인 소믈리에 챗봇 (최종 통합)

실습 파일: `64_voice_rag_chatbot.py`, 사용 자료:
`./chroma_db_categories`, `./chroma_db_wine`,
`data/wine_wiki_articles.json`

```mermaid
flowchart TD
    A["사이드바 모드 선택 (Streamlit UI)"] --> B{"실행 모드 분기"}
    B -->|"카테고리 문서 RAG (44단계)"| C["6종 다중 포맷 업로드 + CategoryVectorStore 검색"]
    B -->|"음식 사진 소믈리에 (54단계)"| D["음식 사진 2-way Vision + Wine Wiki 검색"]
    C --> E["2-way LLM (근거 기반 답변 + 출처 / 범위 밖 거절)"]
    D --> E
    E --> F["텍스트 출력 + 자동 한국어 음성 st.audio (62단계)"]
```

## 앞 단계에서 이어받는 것

[63. 음성 지원 기본 웹 챗봇][r1]의 음성 합성 UI에 `44`단계(다중 포맷
카테고리 문서 RAG)와 `54`단계(음식 사진 Vision + Wine Wiki 소믈리에)를
하나로 통합한 **커리큘럼 최종 완성작**입니다.

## 학습 목표

- 하나의 웹 앱에서 **카테고리 문서 RAG 모드**와 **음식 사진 와인
  소믈리에 모드**를 전환한다.
- 모든 모드에서 출처 표기, 비음식/범위 밖 거절, 자동 음성 답변
  토글(`st.audio`)이 함께 동작함을 확인한다.

## 사전 준비

- `.env` 설정 (`GROQ_API_KEY`, `GROQ_MODEL`, `GROQ_VISION_MODEL`,
  `OLLAMA_MODEL`, `OLLAMA_VISION_MODEL`, `LLM_PROVIDER`)
- 또는 로컬 Ollama (`ollama pull gemma4:e4b`)

## 개념 설명

```text
사이드바 모드 선택
├─ [카테고리 문서 RAG] ─▶ 6종 문서 업로드 ─▶ CategoryVectorStore
  ─▶ 2-way LLM ─┐
└─ [와인 소믈리에] ─▶ 음식 사진 Vision ─▶ Wine Wiki Chroma
  ─▶ 2-way LLM ─┴ ─▶ st.audio 한국어 음성
```

## 단계별 실습

```bash
uv run streamlit run 64_voice_rag_chatbot.py
```

- **문서 RAG + 음성**: 카테고리 선택 및 문서 질문 시 출처와 함께 음성
  플레이어가 생성되는지 확인
- **소믈리에 + 음성**: 음식 사진 업로드 시 와인 추천과 함께 음성
  플레이어가 생성되는지 확인
- **완주**: `11`~`64`단계 전체 파이프라인이 로컬/클라우드 폴백으로
  끊김 없이 동작하는지 확인

## 이번 단계의 한계 → 확장 아이디어

- **단일 로컬 PC용 Streamlit 데모**: FastAPI 백엔드 분리, 사용자 인증,
  STT(음성 입력) 추가
- **기본 500자 TTS 요약 발화**: 스트리밍 TTS 및 문단별 순차 재생

## 확인 문제와 응용 과제

1. `rag_helpers/`의 6개 모듈(`llm_provider`, `rag_utils`,
   `category_store`, `document_parsers`, `wine_wiki`, `tts_service`)이
   `64_voice_rag_chatbot.py`에서 각각 어떤 역할을 맡는지 정리해 보자.

## 문제 해결

- **사진 분석 시 로컬 폴백이 안 됨**: `.env`의
  `OLLAMA_VISION_MODEL=gemma4:e4b` 및 `ollama list` 확인
- **첫 응답이 느림**: 최초 1회 임베딩(`BAAI/bge-m3`)·TTS(`Supertonic`)
  모델 로드 이후부터는 캐싱되어 빨라짐

[r1]: 63_음성지원_기본_웹챗봇.md
