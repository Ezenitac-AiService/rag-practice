# 53. 멀티모달 Vision 기초 (Base)

실습 파일: `53_vision_base.py`, 사용 자료:
`data/samples/sample_food.jpg`

```mermaid
flowchart LR
    A["음식 사진 (sample_food.jpg)"] --> B["Pillow 리사이징 (1024px 이하 JPEG)"]
    B --> C["Base64 인코딩 (4MB 제한 방어)"]
    C --> D{"2-way Vision 모델 호출"}
    D -->|"1순위"| E["Groq Vision (qwen3.8-27b)"]
    D -->|"폴백"| F["로컬 Ollama (gemma4:e4b)"]
    E --> G["음식 종류 및 특징 분석 텍스트"]
    F --> G
```

## 앞 단계에서 이어받는 것

[52. Wine Wiki 교차언어 웹 RAG][r1]까지는 글자(텍스트)만
입력받았습니다. 이제 공용 헬퍼 없이 **이미지를 리사이징·Base64
인코딩해 2-way Vision 모델에 직접 전달하는 구조**를 단일 파일로
익힙니다.

## 학습 목표

- `Pillow`로 이미지를 `<=1024px` JPEG로 줄여 Groq Vision의 <strong>4MB
  Base64 제한(`413` 오류)</strong>을 방어한다.
- `HumanMessage` 멀티모달 형식(`text` + `image_url`)으로 Groq
  Vision(`qwen/qwen3.8-27b`) → Ollama(`OLLAMA_MODEL`, 기본
  `gemma4:e4b`) 2-way 호출을 실행한다.

## 사전 준비

- `.env`에 `GROQ_API_KEY` 입력 또는 로컬 `ollama pull gemma4:e4b`
- *(참고)* `53_vision_base.py`는 단일 파일 기초이므로 로컬 폴백
  모델명으로 `OLLAMA_MODEL`을 사용합니다 (`54`·`64` 웹 앱에서는
  `OLLAMA_VISION_MODEL` 사용).

## 개념 설명

```text
이미지(sample_food.jpg) ─▶ Pillow(<=1024px, JPEG) ─▶ Base64(<=4MB)
  ─▶ Groq Vision ─(실패 시)─▶ Ollama Vision
```

- **Base64 4MB 제한**: Groq Vision API는 원격 URL은 20MB까지
  허용하지만, Base64 직접 전송은 **4MB**가 상한이므로 사전 리사이징이
  필수입니다.

## 단계별 실습

```bash
uv run python 53_vision_base.py
```
*(경로와 질문에서 모두 `Enter`를 누르면
`data/samples/sample_food.jpg`와 기본 한국어 질문으로 실행됩니다.)*

- **이미지 전처리**: 4MB 이하 Base64 Data URI 생성 확인
- **Vision 응답**: Groq Vision 또는 로컬 Ollama Vision이 음식
  그림/사진을 설명하는지 확인

## 이번 단계의 한계 → 다음 단계

- **이미지 설명만 할 뿐 비음식 사진 거절이나 와인 지식 검색(RAG)이
  없음**: Vision 분석 + 비음식 거절 + Wine Wiki RAG 소믈리에 통합

**다음 교안:** [54. 음식 사진 와인 소믈리에 RAG](54_음식사진_와인소믈리에_RAG.md)

## 확인 문제와 응용 과제

1. 직접 찍은 음식 사진 경로를 입력해 Vision 모델이 음식 종류와 특징을
   잘 파악하는지 확인해 보자.

## 문제 해결

- **`413 Payload Too Large`**: Pillow `thumbnail((1024, 1024))` 및
  JPEG `quality=85` 압축이 적용되었는지 확인
- **Groq/Ollama 모두 실패**: `.env`의 `GROQ_API_KEY` 또는 `ollama pull
  gemma4:e4b` 실행 여부 확인

[r1]: 52_WineWiki_교차언어_웹RAG.md
