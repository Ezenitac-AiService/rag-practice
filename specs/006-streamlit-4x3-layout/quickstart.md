# Quickstart: Verify Streamlit Layout & 70-Column Compliance

```bash
# 1. Verify .streamlit/config.toml loads without warnings
uv run streamlit config show | grep -E "baseFontSize|headingFontSizes|paddingTop|paddingBottom"

# 2. Verify zero deprecated use_container_width and explicit layout/sidebar on all 10 apps
uv run python -c "
from pathlib import Path
apps = sorted([*Path('.').glob('3[1-4]_*.py'), *Path('.').glob('4[24]_*.py'), *Path('.').glob('5[24]_*.py'), *Path('.').glob('6[34]_*.py')])
assert len(apps) == 10
for p in apps:
    txt = p.read_text(encoding='utf-8')
    assert 'use_container_width' not in txt, f'{p} still uses use_container_width'
    assert 'layout=\"centered\"' in txt, f'{p} missing layout=centered'
    expected_sb = 'collapsed' if p.name[:2] in {'31', '32', '33'} else 'auto'
    assert f'initial_sidebar_state=\"{expected_sb}\"' in txt, f'{p} missing sidebar={expected_sb}'
print('All 10 Streamlit apps passed layout/sidebar/deprecation check.')
"

# 3. Verify 70-column width across all 50 files, AppTest smoke check, py_compile -W error, and pytest
uv run python -c "
import re, unicodedata
from pathlib import Path
def col_w(s): return sum(2 if unicodedata.east_asian_width(c) in ('W', 'F') else 1 for c in s)
def is_exempt(line):
    s = line.strip()
    return bool(re.search(r'https?://\S+', s) or re.match(r'^\[[^\]]+\]:\s*\S+$', s) or re.match(r'^(\*\*다음 교안:\*\*\s*)?\[[^\]]+\]\([^)]+\)$', s))
files = [Path('README.md'), *sorted(Path('docs').glob('*.md')), *sorted(Path('.').glob('[1-6][0-9]_*.py'))]
assert len(files) == 50
bad = [(str(p), i, col_w(l)) for p in files for i, l in enumerate(p.read_text(encoding='utf-8').splitlines(), 1) if col_w(l) > 70 and not is_exempt(l)]
assert not bad, bad
print('50 files: 0 width violations.')
"
uv run python -c "
from streamlit.testing.v1 import AppTest
at = AppTest.from_file('31_streamlit_ui_base.py').run()
assert not at.exception
print('AppTest smoke check passed for 31_streamlit_ui_base.py.')
"
uv run python -W error -m py_compile [1-6][0-9]_*.py
uv run pytest -v
```
