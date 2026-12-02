# Quickstart: Verify 70-Column Projector Formatting

```bash
# 1. Check 70-column display width across all 50 files
uv run python -c "
import re, unicodedata
from pathlib import Path

def col_w(s: str) -> int:
    return sum(2 if unicodedata.east_asian_width(c) in ('W', 'F') else 1 for c in s)

def is_exempt(line: str) -> bool:
    s = line.strip()
    if re.search(r'https?://\S+', s):
        return True
    if re.match(r'^\[[^\]]+\]:\s*\S+$', s):
        return True
    if re.match(r'^(\*\*다음 교안:\*\*\s*)?\[[^\]]+\]\([^)]+\)$', s):
        return True
    return False

files = [Path('README.md'), *sorted(Path('docs').glob('*.md')), *sorted(Path('.').glob('[1-6][0-9]_*.py'))]
assert len(files) == 50, f'Expected 50 files, got {len(files)}'

violations = []
for p in files:
    for i, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
        w = col_w(line)
        if w > 70 and not is_exempt(line):
            violations.append((str(p), i, w, line))

print('Violations:', len(violations))
for v in violations[:20]:
    print(' ', v)
assert not violations
"

# 2. Verify Python syntax, Markdown links, 8-section guides, .py refs, and pytest
uv run python -m py_compile [1-6][0-9]_*.py
uv run python -c "
import re
from pathlib import Path
docs = sorted(Path('docs').glob('*.md'))
assert len(docs) == 25
broken = []
for md in [Path('README.md'), *docs]:
    txt = md.read_text(encoding='utf-8')
    for target in re.findall(r'\[[^\]]+\]\(([^)#]+)\)', txt):
        if not target.startswith(('http://', 'https://', 'file://')) and not (md.parent / target).resolve().exists():
            broken.append((str(md), target))
    for target in re.findall(r'^\[[^\]]+\]:\s*(\S+)$', txt, flags=re.M):
        if not target.startswith(('http://', 'https://', 'file://')) and not (md.parent / target).resolve().exists():
            broken.append((str(md), target))
assert not broken, f'Broken links: {broken}'
required = ['## 앞 단계에서 이어받는 것', '## 학습 목표', '## 사전 준비', '## 개념 설명', '## 단계별 실습', '## 이번 단계의 한계', '## 확인 문제와 응용 과제', '## 문제 해결']
for md in sorted(Path('docs').glob('[1-6][0-9]_*.md')):
    t = md.read_text(encoding='utf-8')
    assert all(s in t for s in required), f'{md} missing section'
print('Links and 24x8 guide sections verified.')
"
uv run pytest -v
```
