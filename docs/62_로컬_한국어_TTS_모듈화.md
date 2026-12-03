# 62. 로컬 한국어 TTS 모듈화

실습 파일: `62_local_korean_tts.py`, 출력 파일:
`outputs/stage62_korean_sample.wav`

```mermaid
flowchart LR
    A["LLM 텍스트 답변 (마크다운 / URL 포함)"] --> B["텍스트 정제 (sanitize_text_for_tts)"]
    B --> C["공용 캐시 TTS 엔진 (tts_service.py)"]
    C --> D["메모리 내 16-bit WAV 바이트 반환"]
    D --> E["합성 속도 (RTF) 검증"]
```

## 앞 단계에서 이어받는 것

[61. 로컬 한국어 TTS 기초][r1]의 단순 합성을 웹 챗봇에 연결하려면
마크다운/URL 제거, 빈 입력 방어, 메모리 내 WAV 바이트 반환이
필요합니다. 이번 단계에서는 `rag_helpers/tts_service.py`를 통해 실무형
TTS 모듈과 속도(RTF)를 확인합니다.

## 학습 목표

- `sanitize_text_for_tts`가 마크다운 기호, URL, 출처 번호(`[1]`),
  500자 초과 문장을 어떻게 정제하는지 확인한다.
- 빈 문자열이나 문장부호만 있는 입력을 안전하게 거절하고, 오디오 길이
  대비 합성 시간(RTF)을 측정한다.

## 사전 준비

- 외부 API 키 불필요 (로컬 CPU 실행, `61`단계 캐시 재사용)

## 개념 설명

```text
LLM 답변(마크다운/URL 포함) ─▶ sanitize_text_for_tts
  ─▶ 캐싱된 TTS 엔진 ─▶ 16-bit WAV bytes (메모리)
```

- **RTF (Real-Time Factor)**: `합성 소요 시간 / 오디오 길이`. `1.0`
  미만이면 오디오 재생 시간보다 더 빠르게 생성된다는 뜻입니다.

## 단계별 실습

```bash
uv run python 62_local_korean_tts.py
```

- **속도(RTF)**: 오디오 길이(초), 소요 시간(초), `RTF` 출력 확인
- **예외 방어**: `'   '` 및 `'... !!! ???'` 입력이 `ValueError`로
  안전하게 거절되는지 확인

## 이번 단계의 한계 → 다음 단계

- **아직 단독 스크립트에서만 음성 생성**: 기본 Streamlit 웹
  챗봇(`32`)에 자동 음성 토글 연결

**다음 교안:** [63. 음성 지원 기본 웹 챗봇](63_음성지원_기본_웹챗봇.md)

## 확인 문제와 응용 과제

1. `rag_helpers/tts_service.py`의 `MAX_TTS_CHARS = 500`이 문장 끝(`.`,
   `!`, `?`) 기준으로 어떻게 자르는지 확인해 보자.

## 문제 해결

- **합성 속도가 느림**: 최초 1회 모델 로드 시간 포함 여부 확인 (웹
  챗봇에서는 캐싱으로 2번째부터 빨라짐)

[r1]: 61_로컬_한국어_TTS_기초.md
