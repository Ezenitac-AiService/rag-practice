# Quickstart Validation: Feature `016-streamlit-upload-base-and-step-audit`

```bash
# 1) Verify <= 79-char # comments and strict bytecode compile across all 26 lessons
uv run python -c "import glob; bad=[(f,i+1,len(l)) for f in sorted(glob.glob('[1-6][0-9]_*.py')) for i,l in enumerate(open(f).read().splitlines()) if l.lstrip().startswith('#') and len(l)>79]; assert not bad, bad"
uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py

# 2) Run CLI, AppTest, and GFM Markdown tests
uv run pytest tests/test_lab_outputs.py tests/test_markdown_gfm.py -v

# 3) Run full offline regression suite
uv run pytest -m "not live_llm" -v
```
