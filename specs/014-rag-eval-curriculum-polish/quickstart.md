# Quickstart Validation: Feature `014-rag-eval-curriculum-polish`

## 1. Automated Verification Commands

```bash
# 1) Syntax & strict bytecode compile check
uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py

# 2) Streamlit AppTest, GFM Markdown, and RAG Triad evaluation checks
uv run pytest tests/test_lab_outputs.py tests/test_markdown_gfm.py tests/test_rag_eval.py -v

# 3) Full offline regression suite
uv run pytest -m "not live_llm" -v
```

## 2. Expected Outcomes

- `33_streamlit_rag_chatbot.py` renders cleanly in `AppTest`, exposes the collapsible self-evaluation panel, and evaluates both passing and failing Triad presets in `< 5s` offline.
- `21_tabular_rag.py` and `docs/21_엑셀표_RAG.md` clearly explain `4086000` vs `4,086,000` numeric formatting equivalence in plain Korean.
- `docs/RAG_품질검증_및_카세트_운영가이드.md` passes all GFM checks (`tests/test_markdown_gfm.py`).
