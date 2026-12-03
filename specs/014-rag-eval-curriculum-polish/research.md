# Research Notes: Curriculum Self-Evaluation, Numeric Formatting & Cassette Maintenance

## Decisions

### 1. Placement of Learner-Facing Self-Evaluation Panel (`FR-001`)
- **Decision**: Place a collapsible `st.expander("🔍 RAG 답변 근거성 자가 평가 (RAG Triad 체험)", expanded=False)` inside `33_streamlit_rag_chatbot.py` using `rag_helpers.rag_eval.verify_groundedness` and `verify_out_of_scope_refusal`.
- **Rationale**: `33_streamlit_rag_chatbot.py` is the first Streamlit RAG chatbot in the curriculum where learners see retrieved context + generated answer side-by-side. Keeping the panel collapsed by default preserves beginner UI clarity while allowing one-click offline sample checks (Pass / Hallucination / Out-of-Scope Refusal) and optional inspection of the latest chat response.
- **Alternatives considered**: Adding a separate standalone CLI script or modifying `11`–`24` beginner scripts; rejected to preserve beginner pacing and match user clarification (`Option A`).

### 2. Tabular Numeric Formatting Pedagogical Note (`FR-003`)
- **Decision**: Add concise Korean comments in `21_tabular_rag.py` and a dedicated callout/note in `docs/21_엑셀표_RAG.md` explaining why `4086000` in `car_prices.xlsx` may appear as `4,086,000` in LLM answers.
- **Rationale**: Observed in Feature `013` live Groq (`openai/gpt-oss-120b`) testing; explaining this prevents learner confusion while keeping `car_prices.xlsx` unmodified.
- **Alternatives considered**: Modifying `car_prices.xlsx` or `format_car_price_rows()`; rejected to keep source data authentic.

### 3. Cassette Maintenance Guide (`FR-004`)
- **Decision**: Document a step-by-step procedure and secret-scrubbing checklist in `docs/RAG_품질검증_및_카세트_운영가이드.md` referencing `uv run pytest tests/test_rag_grounding.py -m live_llm -v` and `-m "not live_llm" -v`.
- **Rationale**: Keeps maintenance lightweight and documentation-focused per user clarification (`Option A`), automatically covered by `tests/test_markdown_gfm.py`.
- **Alternatives considered**: Building an automated cassette-rewriting CLI tool; rejected as unnecessary complexity (`Option A`).
