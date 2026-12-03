# 32. Streamlit 기본 웹 챗봇 (2-way LLM)

실습 파일: `32_streamlit_chatbot.py`

```mermaid
sequenceDiagram
    participant U as 사용자 브라우저
    participant S as Streamlit (session_state)
    participant L as 2-way LLM (rag_helpers)
    U->>S: 채팅 입력
    S->>S: 누적 대화를 Human/AIMessage로 변환
    S->>L: invoke_with_fallback 호출 (Groq -> Ollama)
    L-->>S: AI 답변 반환
    S-->>U: 채팅창 표시 및 세션 상태 저장
```

## 앞 단계에서 이어받는 것

[31. Streamlit 웹 채팅 UI 기초][r1]에서 대화 기록을 유지하는 웹 채팅
UI를 만들었습니다. 이제 에코 응답 대신 `rag_helpers.llm_provider`를
연결해 실제 AI와 대화합니다.

## 학습 목표

- `st.session_state`의 대화 기록을 `HumanMessage` / `AIMessage`로
  변환해 LLM에 전달한다.
- 2-way LLM 폴백을 웹 UI에서 실시간으로 활용한다.

## 사전 준비

- `.env` 설정 (또는 로컬 Ollama 실행)

## 개념 설명

```text
st.session_state.messages ─▶ LangChain 메시지 리스트
  ─▶ invoke_with_fallback ─▶ AI 답변 표시 & 저장
```

- **대화 문맥 유지**: 직전 질문만 보내지 않고 이전 대화 기록을 함께
  넘겨야 맥락을 이어서 답할 수 있습니다.

## 단계별 실습

```bash
uv run streamlit run 32_streamlit_chatbot.py
```

- **멀티턴 대화**: "내 이름은 홍길동이야" 후 "내 이름이 뭐지?" 질문 시
  기억하는지 확인
- **폴백 확인**: 어느 프로바이더(`groq`/`ollama`)가 응답했는지 안내
  확인

## 이번 단계의 한계 → 다음 단계

- **아직 사내 PDF/문서(RAG)가 연결되지 않아 내부 지식을 모름**: 사전
  색인된 PDF 벡터 저장소를 웹 챗봇에 연결

**다음 교안:** [33. Streamlit PDF RAG 챗봇](33_Streamlit_PDF_RAG_챗봇.md)

## 확인 문제와 응용 과제

1. 사이드바에 "대화 초기화" 버튼을 누르거나 새로고침하면
   `st.session_state`가 어떻게 변하는가?

## 문제 해결

- **Groq 429 한도 초과**: 자동으로 로컬 Ollama로 전환되므로 Ollama
  실행 상태(`ollama list`) 확인

[r1]: 31_Streamlit_웹UI_기초.md
