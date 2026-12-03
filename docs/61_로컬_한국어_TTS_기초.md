# 61. 로컬 한국어 TTS 기초 (Base)

실습 파일: `61_local_korean_tts_base.py`, 출력 파일:
`outputs/stage61_korean_base.wav`

```mermaid
flowchart LR
    A["한국어 입력 문장"] --> B["Supertonic ONNX 로컬 TTS (CPU)"]
    C["화자 스타일 선택 (M1~M5 / F1~F5)"] --> B
    B --> D["음성 파일 저장 (.wav)"]
    D --> E["OS 기본 오디오 재생 (winsound / aplay)"]
```

## 앞 단계에서 이어받는 것

[54. 음식 사진 와인 소믈리에 RAG][r1]까지 텍스트·이미지 RAG를
완성했습니다. 이제 챗봇 답변을 귀로 들을 수 있도록, 공용 헬퍼 없이
**Supertonic ONNX 로컬 TTS 엔진**을 단일 파일에서 직접 호출해 봅니다.

## 학습 목표

- `supertonic.TTS(auto_download=True)`로 CPU에서 한국어 음성을
  합성(`lang="ko"`)한다.
- 지원 화자 10종(`남성 M1~M5`, `여성 F1~F5`)을 확인하고, `.wav` 저장
  직후 OS 기본 기능으로 재생한다.

## 사전 준비

- 외부 API 키 불필요 (100% 로컬 CPU 실행)
- 최초 실행 시 Supertonic ONNX 모델(~400MB)이
  `~/.cache/supertonic3/`에 1회 자동 저장됨

## 개념 설명

```text
input(한국어 문장) ─▶ TTS.get_voice_style("M1")
  ─▶ TTS.synthesize(lang="ko") ─▶ .wav 저장
  ─▶ OS 재생(winsound / aplay)
```

- **추가 패키지 없는 재생**: Windows 10은 파이썬 기본 내장 `winsound`,
  Ubuntu는 기본 `aplay`를 사용해 별도 오디오 라이브러리 설치 없이 바로
  소리를 재생합니다.

## 단계별 실습

```bash
uv run python 61_local_korean_tts_base.py
```

- **`.wav` 생성**: `outputs/stage61_korean_base.wav` 파일 생성 확인
- **바로 재생**: 스크립트 종료 직전 스피커로 한국어 음성이 재생되는지
  확인

## 이번 단계의 한계 → 다음 단계

- **마크다운 기호(`**`, URL, `[1]`)를 그대로 읽거나 빈 입력 시 오류
  위험**: 텍스트 정제·엔진 캐싱·예외 처리·속도(RTF)를 담은
  `tts_service` 모듈화

**다음 교안:** [62. 로컬 한국어 TTS 모듈화](62_로컬_한국어_TTS_모듈화.md)

## 확인 문제와 응용 과제

1. `voice_name="M1"`을 `"F1"` 또는 `"M2"`로 바꾸어 실행해 목소리
   차이를 비교해 보자.

## 문제 해결

- **Linux에서 소리가 안 남**: 오디오 출력 장치 또는 `aplay` 설치 여부
  확인 (`outputs/stage61_korean_base.wav` 파일은 정상 생성됨)

[r1]: 54_음식사진_와인소믈리에_RAG.md
