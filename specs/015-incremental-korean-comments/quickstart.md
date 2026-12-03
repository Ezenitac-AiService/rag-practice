# Quickstart Validation: Feature `015-incremental-korean-comments`

## 1. Automated Verification Commands

```bash
# 1) Check all # comment lines in [1-6][0-9]_*.py are <= 79 chars
uv run python -c "import glob; bad=[(f,i+1,len(l)) for f in sorted(glob.glob('[1-6][0-9]_*.py')) for i,l in enumerate(open(f).read().splitlines()) if l.lstrip().startswith('#') and len(l)>79]; print('OVER_79:', len(bad), bad[:10]); assert not bad"

# 2) Strict bytecode compile check across all 24 lessons and helpers
uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py

# 3) Full offline regression suite
uv run pytest -m "not live_llm" -v
```
