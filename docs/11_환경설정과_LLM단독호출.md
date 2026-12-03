# 11. 환경 설정과 LLM 단독 호출

실습 파일: `11_settings_and_llm.py`, 설정 파일: `.env`

```mermaid
flowchart LR
    A["사용자 질문 (사내 규정 / PDF 내용)"] --> B{"2-way LLM 호출 (.env 설정)"}
    B -->|"1순위 (키 있음)"| C["Groq 클라우드 LLM"]
    B -->|"2순위 (키 없음 / 429 폴백)"| D["로컬 Ollama (gemma4:e4b)"]
    C --> E["답변 생성 (외부 문서 미연결로 환각 한계 확인)"]
    D --> E
```

## 앞 단계에서 이어받는 것

[00. 설치와 환경 점검][r1]에서 `uv` 가상환경, `.env` 설정, 로컬
Ollama(`gemma4:e4b`) 준비를 마쳤습니다. 이제 실제로 LLM을 단독 호출해
보며 <strong>"왜 RAG가 필요한가?"</strong>를 직접 체험합니다.

## 학습 목표

- `.env`에서 환경 변수를 불러와 클라우드 Groq 우선 → 로컬 Ollama 폴백
  연결을 구현한다.
- 외부 문서를 연결하지 않은 일반 LLM에게 우리 회사 내부/최신 PDF
  내용을 물었을 때의 한계를 확인한다.

## 사전 준비

- `.env`에 `GROQ_API_KEY` 입력 (또는 로컬 전용 시
  `LLM_PROVIDER=ollama` + `ollama pull gemma4:e4b`)

## 개념 설명

```text
질문 ──▶ [2-way LLM] ──▶ (1) Groq 클라우드 시도
└─ 키 없음 / 429 한도 초과 ─▶ (2) 로컬 Ollama 폴백
```

- **LLM (거대 언어 모델)**: 방대한 공개 텍스트를 미리 학습한 AI로,
  학습 이후의 최신 규정이나 비공개 내부 문서는 알지 못합니다.
- **환각(Hallucination)**: 모르는 내용을 "모른다"고 하지 않고
  그럴듯하게 지어내는 현상입니다.

## 단계별 실습

```bash
uv run python 11_settings_and_llm.py
```

- **환경 변수 로드**: `LLM_PROVIDER`, `GROQ_API_KEY` 설정 여부 출력
  확인
- **2-way 폴백**: Groq 키를 비우거나 `LLM_PROVIDER=ollama`로 두고 로컬
  전환 확인
- **RAG 필요성**: 내부 PDF 3장 핵심 원칙 질문 시 정확한 원문을 모름을
  확인

## 이번 단계의 한계 → 다음 단계

- **일반 LLM은 `전자정부웹사이트UIUX가이드라인.pdf` 내용을 모름**: 긴
  문서를 읽어 작은 조각으로 나누는 청킹 학습

**다음 교안:** [12. 문서 로딩과 청킹](12_문서로딩과_청킹.md)

## 확인 문제와 응용 과제

1. `.env`에서 `LLM_PROVIDER=ollama`로 바꾼 뒤 다시 실행하면 어떤
   프로바이더가 응답하는가?
2. `sample_question`을 회사 내부 규정이나 어제 발생한 사건 질문으로
   바꿔 실행해 보자.

## 문제 해결

- **`GROQ_API_KEY` 미설정 오류**: `LLM_PROVIDER=auto`에서는 자동으로
  Ollama로 전환되므로 Ollama 실행 여부 확인
- **`지원하지 않는 LLM_PROVIDER 값`**: `.env`에 `auto`, `groq`,
  `ollama` 중 하나만 입력

[r1]: 00_설치와_환경점검.md
