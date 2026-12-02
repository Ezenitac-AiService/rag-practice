# Quickstart: Verify Wine Wiki Collection Control

```bash
# 1. Run unit tests (including limit, skip_existing, changed_only)
uv run pytest tests/test_wine_wiki.py -v

# 2. Smoke-test 51_wine_wiki_base.py with default Enter (0 = reuse snapshot)
printf "\n\n" | uv run python 51_wine_wiki_base.py

# 3. Verify 70-column line width on edited lesson scripts, py_compile -W error, and full pytest
uv run python -c "
import re, unicodedata
from pathlib import Path
def col_w(s): return sum(2 if unicodedata.east_asian_width(c) in ('W', 'F') else 1 for c in s)
def is_exempt(line):
    s = line.strip()
    return bool(re.search(r'https?://\S+', s) or re.match(r'^\[[^\]]+\]:\s*\S+$', s) or re.match(r'^(\*\*다음 교안:\*\*\s*)?\[[^\]]+\]\([^)]+\)$', s))
for p in [Path('51_wine_wiki_base.py'), Path('52_wine_wiki_rag.py'), Path('54_wine_sommelier_vision_rag.py'), Path('64_voice_rag_chatbot.py')]:
    bad = [(i, col_w(l), l) for i, l in enumerate(p.read_text(encoding='utf-8').splitlines(), 1) if col_w(l) > 70 and not is_exempt(l)]
    assert not bad, f'{p}: {bad}'
print('51 & 52: 0 width violations.')
"
uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/wine_wiki.py
uv run pytest -v
```
