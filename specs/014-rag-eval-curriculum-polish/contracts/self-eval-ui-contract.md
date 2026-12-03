# Contract: Step 33 Self-Evaluation Expander UI

## Component Location
- File: `33_streamlit_rag_chatbot.py`
- Container: `st.expander("🔍 RAG 답변 근거성 자가 평가 (RAG Triad 체험)", expanded=False)`

## Offline Sample Mode (Always Available)
- Selector (`st.selectbox`) with at least 3 presets:
  1. **정상 근거 답변 예시** → `verify_groundedness(...)` returns `passed == True`
  2. **환각(근거 누락/왜곡) 실패 예시** → `verify_groundedness(...)` returns `passed == False`, `failed_leg == "Groundedness"`, Korean diagnosis + upgrade hint
  3. **범위 밖 질문 거절 예시** → `verify_out_of_scope_refusal(...)` returns `passed == True`
- Button (`st.button("자가 평가 실행", ...)`) triggers evaluation and renders Korean result (`st.success` when `passed`, `st.error` with `failed_leg` + `diagnosis` when failed).

## Live Chat Turn Mode (Optional when a chat turn exists)
- If `st.session_state` has a latest retrieved context & answer from Step 33 chat, allow evaluating that latest answer with user-entered expected keywords (comma-separated) without requiring external API calls during evaluation.
