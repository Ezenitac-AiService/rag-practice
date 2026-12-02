# Data Model & Verification Rules: 70-Column Width Standard

**Feature**: `005-projector-line-width`  
**Date**: 2026-12-02

## 1. Display-Width Function

```python
import unicodedata

def display_width(line: str) -> int:
    return sum(2 if unicodedata.east_asian_width(c) in ("W", "F") else 1 for c in line)
```

## 2. In-Scope File Sets (50 Files Total)

- `README.md` (1 file)
- `docs/*.md` (25 files: `00` + `11`–`64`)
- `[1-6][0-9]_*.py` (24 files: `11`–`64`)

## 3. Exemption Predicate (Strict, Narrow)

A line with `display_width(line) > 70` is exempt **only if**:
- It contains a single unbreakable `http://` or `https://` URL, OR
- It is a standalone Markdown reference-link definition (`[id]: target`) or a standalone link line (`**다음 교안:** [label](target)` / `[label](target)` with no extra prose).
All other lines (prose, comments, Python code, ASCII diagrams, headings, tables, list items) MUST satisfy `display_width(line) <= 70`.
