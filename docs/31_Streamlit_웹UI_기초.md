# 31. Streamlit 웹 채팅 UI 기초 (Base)

실습 파일: `31_streamlit_ui_base.py`

```mermaid
sequenceDiagram
    participant U as 사용자 브라우저
    participant S as Streamlit 화면
    participant M as session_state.messages
    U->>S: st.chat_input으로 메시지 입력
    S->>M: 대화 목록에 사용자 메시지 저장
    S->>M: LLM 없이 에코(메아리) 응답 저장
    M-->>S: 화면 재실행(rerun) 시 전체 대화 다시 표시
```

## 앞 단계에서 이어받는 것

[23. 현대적 마크다운 PDF RAG][r1]까지 터미널(CLI)에서 RAG를
구현했습니다. 이제 브라우저에서 동작하는 웹 챗봇을 만들기 위해, LLM
연결 없이 **Streamlit 채팅 UI와 세션 상태**만 가장 단순하게 익힙니다.

## 학습 목표

- `st.chat_message`, `st.chat_input`, `st.session_state`의 동작 원리를
  이해한다.
- 화면이 새로고침(rerun)되어도 이전 대화 기록이 유지되는 구조를
  확인한다.

## 사전 준비

- 외부 LLM API 및 벡터 DB 불필요 (로컬 CPU 실행)

## 개념 설명

```text
사용자 입력(st.chat_input) ─▶ session_state.messages 저장
  ─▶ 화면 재실행(rerun) ─▶ 전체 대화 다시 그리기
```

- **`st.session_state`**: Streamlit은 입력이 들어올 때마다 스크립트를
  위에서부터 다시 실행하므로, 대화 목록은 반드시 `st.session_state`에
  보관해야 사라지지 않습니다.

## 단계별 실습

```bash
uv run streamlit run 31_streamlit_ui_base.py
```

- **브라우저 실행**: 자동으로 열린 웹 페이지에 안내 문구와 입력창이
  표시되는지 확인
- **멀티턴 유지**: 2~3번 메시지를 보냈을 때 이전 대화가 사라지지 않고
  누적되는지 확인

## 이번 단계의 한계 → 다음 단계

- **입력을 그대로 되돌려주는 에코 응답만 가능함**: 웹 채팅 UI에 2-way
  LLM을 연결해 실제 AI 응답 생성

**다음 교안:** [32. Streamlit 기본 웹 챗봇](32_Streamlit_기본_웹챗봇.md)

## 확인 문제와 응용 과제

1. `st.session_state.messages`를 사용하지 않고 일반 파이썬 리스트만
   쓰면 어떤 일이 생기는가?

## 문제 해결

- **`uv run python 31_...` 실행 시 웹이 안 열림**: Streamlit 앱은
  반드시 `uv run streamlit run 31_streamlit_ui_base.py`로 실행

[r1]: 24_현대적_마크다운_PDF_RAG.md
