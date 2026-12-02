# Quickstart: Verify `README.md` & `docs/` Alignment

```bash
# 1. Verify all 25 docs/*.md files exist
ls -1 docs/*.md | wc -l  # Expected: 25

# 2. Verify all relative Markdown links in README.md and docs/*.md resolve
uv run python -c "
import re
from pathlib import Path

broken = []
for md in [Path('README.md'), *sorted(Path('docs').glob('*.md'))]:
    text = md.read_text(encoding='utf-8')
    for target in re.findall(r'\[[^\]]+\]\(([^)#]+)\)', text):
        if target.startswith(('http://', 'https://', 'file://')):
            continue
        resolved = (md.parent / target).resolve()
        if not resolved.exists():
            broken.append((str(md), target))

print('Broken links:', broken)
assert not broken, f'Found broken links: {broken}'
"

# 3. Verify all 24 lesson guides contain the 8 required sections
uv run python -c "
from pathlib import Path
required = [
    '## 앞 단계에서 이어받는 것', '## 학습 목표', '## 사전 준비', '## 개념 설명',
    '## 단계별 실습', '## 이번 단계의 한계', '## 확인 문제와 응용 과제', '## 문제 해결',
]
for md in sorted(Path('docs').glob('[1-6][0-9]_*.md')):
    text = md.read_text(encoding='utf-8')
    missing = [s for s in required if s not in text]
    assert not missing, f'{md} missing sections: {missing}'
print('All 24 lesson guides passed 8-section check.')
"

# 4. Verify every .py reference in README.md and docs/*.md exists on disk
uv run python -c "
import re
from pathlib import Path
ignored = {'01_settings.py', '02_RAG.py', '03_PDF_RAG.py'}
existing = {p.name for p in Path('.').glob('*.py')} | {p.name for p in Path('rag_helpers').glob('*.py')}
bad = []
for md in [Path('README.md'), *sorted(Path('docs').glob('*.md'))]:
    for py in re.findall(r'[가-힣A-Za-z0-9_]+\.py', md.read_text(encoding='utf-8')):
        if py not in ignored and py not in existing:
            bad.append((str(md), py))
assert not bad, f'Non-existent .py references: {bad}'
print('All .py references verified.')
"

# 5. Verify existing tests still pass
uv run pytest -v
```
