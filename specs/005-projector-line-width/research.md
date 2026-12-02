# Phase 0 Research: Projector-Friendly 70-Column Formatting

**Feature**: `005-projector-line-width`  
**Date**: 2026-12-02

## 1. Display-Width Measurement Standard

Using Python stdlib `unicodedata.east_asian_width(ch)`:
- Characters with `EastAsianWidth in ('W', 'F')` (Hangul syllables, CJK, fullwidth punctuation) count as **2 display columns**.
- All other characters (ASCII, halfwidth) count as **1 display column**.
- Target maximum: **70 display columns** per line.

## 2. Current Baseline Breakdown

- `README.md`: 44 lines > 70 cols (max 270 cols) — primarily the 5-column roadmap table, folder structure table, and `uv add` single-line command.
- `docs/*.md` (25 files): 288 lines > 70 cols (max 278 cols) — primarily `단계별 실습` / `문제 해결` / `이번 단계의 한계` Markdown tables, horizontal ASCII pipelines, and long Korean prose sentences.
- `[1-6][0-9]_*.py` (24 files): 566 lines > 70 cols (max 237 cols) — `# ===...` 80-col divider bars, long `#` Korean comments, `[이전/이번/다음 단계]` `print(...)` lines, and long Streamlit `st.info` / `st.markdown` / `st.caption` / prompt strings.

## 3. Formatting Strategy by Construct

1. **Markdown Prose & Lists (`README.md`, `docs/*.md`)**: Wrap at <= 70 display columns along word/clause boundaries.
2. **Markdown Tables**:
   - Compact tables that already fit <= 70 columns stay as tables.
   - Wide tables (such as `README.md` roadmap, `docs/00` env table, `단계별 실습` / `문제 해결` / `한계` tables) are converted into clean <= 70-column structured bullet/sub-bullet blocks.
3. **ASCII Diagrams**: Re-layout wide horizontal `A ─▶ B ─▶ C ─▶ D` chains into stacked multi-line flow diagrams (<= 70 cols per line).
4. **Long Shell Commands (`uv add ...`)**: Wrap across multiple lines using trailing `\`.
5. **Python Lesson Scripts (`[1-6][0-9]_*.py`)**:
   - Shorten `# ===...` banners to `# ` + `=` * 68 (70 cols).
   - Wrap `#` Korean comments and docstrings cleanly at <= 70 cols.
   - Wrap long `print(...)`, `st.*(...)`, and prompt strings using implicit string literal concatenation inside parentheses `(...)` so runtime output stays identical.
   - Wrap multi-argument function calls and imports across lines with 4-space indentation.
6. **Narrow Exemptions**: Only lines containing a single unbreakable `http(s)://` URL or a relative Markdown link `(docs/...)` that cannot be split without breaking the link target are exempted in the width checker.
