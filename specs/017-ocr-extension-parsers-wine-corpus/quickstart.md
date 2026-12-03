# Quickstart Validation: Feature `017-ocr-extension-parsers-wine-corpus`

```bash
# 1) Verify <= 79-char # comments and strict bytecode compile
uv run python -c "import glob; bad=[(f,i+1,len(l)) for f in sorted(glob.glob('[1-6][0-9]_*.py')) for i,l in enumerate(open(f).read().splitlines()) if l.lstrip().startswith('#') and len(l)>79]; assert not bad, bad"
uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py

# 2) Verify wine corpus count >= 35 and run full offline regression suite
uv run python -c "import json; d=json.loads(open('data/wine_wiki_articles.json').read()); print('articles:', len(d)); assert len(d) >= 35"
uv run pytest -m "not live_llm" -v
```
