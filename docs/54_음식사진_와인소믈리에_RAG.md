# 54. 음식 사진 Vision + Wine Wiki 소믈리에 RAG

실습 파일: `54_wine_sommelier_vision_rag.py`, 사용 자료:
`data/samples/sample_food.jpg`, `./chroma_db_wine`

```mermaid
flowchart LR
    A["업로드 사진"] --> B["이미지 전처리 + 2-way Vision (53단계)"]
    B --> C{"음식 사진 여부 판별"}
    C -->|"비음식 사진"| D["정중한 분석 거절 안내"]
    C -->|"음식 사진"| E["Wine Wiki Chroma 검색 (52단계)"]
    E --> F["2-way LLM 와인 페어링 추천 + 출처"]
```

## 앞 단계에서 이어받는 것

[53. 멀티모달 Vision 기초][r1]에서 이미지를 분석하는 2-way Vision
호출을 배웠습니다. 이제 `rag_helpers/llm_provider.py`의
`invoke_vision_with_fallback`과 `52`단계의 Wine Wiki RAG를 결합해
**음식 사진 기반 AI 와인 소믈리에**를 구현합니다.

## 학습 목표

- 업로드된 사진이 음식인지 판별하고, **비음식 사진은 안전하게
  거절**한다.
- 인식한 음식 설명을 쿼리로 삼아 `chroma_db_wine`에서 어울리는 와인을
  검색·추천한다.

## 사전 준비

- `.env` 설정 (`GROQ_VISION_MODEL=qwen/qwen3.8-27b`, 로컬 폴백
  `OLLAMA_VISION_MODEL=gemma4:e4b`)

## 개념 설명

```text
음식 사진 ─▶ prepare_image_data_uri
  ─▶ invoke_vision_with_fallback ─┬─ 비음식 ─▶ 정중한 거절
└─ 음식 ─▶ Wine Wiki RAG ─▶ 와인 추천 + 출처
```

## 단계별 실습

```bash
uv run streamlit run 54_wine_sommelier_vision_rag.py
```

- **음식 사진 추천**: 음식 사진 업로드 시 음식 특징 분석 + Wine Wiki
  근거 기반 와인 추천 확인
- **비음식 거절**: 문서/풍경/인물 사진 업로드 시 와인 추천 대신 음식
  사진을 올려달라고 거절하는지 확인

## 이번 단계의 한계 → 다음 단계

- **모든 답변이 화면 텍스트로만 출력됨**: 클라우드 유료 API 없이
  CPU에서 말로 들려주는 로컬 한국어 TTS 기초

**다음 교안:** [61. 로컬 한국어 TTS 기초](61_로컬_한국어_TTS_기초.md)

## 확인 문제와 응용 과제

1. 같은 음식 사진에 "가성비 좋은 화이트 와인 위주로"처럼 추가 질문을
   함께 적어 결과가 어떻게 바뀌는지 비교해 보자.

## 문제 해결

| 증상 | 조치 |
| --- | --- |
| `OLLAMA_VISION_MODEL` 모델 없음 | `ollama pull gemma4:e4b` 실행 |

[r1]: 53_멀티모달_Vision_기초.md
