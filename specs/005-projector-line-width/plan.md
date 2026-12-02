# Implementation Plan: Projector-Friendly 70-Column Line Width Formatting

**Branch**: `005-projector-line-width` | **Date**: 2026-12-02 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/005-projector-line-width/spec.md)

**Input**: Feature specification from `/specs/005-projector-line-width/spec.md`

## Summary

Reformat all 50 teaching files (`README.md`, 25 `docs/*.md` guides, and 24 `[1-6][0-9]_*.py` lesson scripts) to fit within 70 monospace display columns (East Asian wide = 2, narrow = 1) for large-font classroom projection, converting wide Markdown tables into structured <= 70-column lists/blocks and wrapping Python comments/strings without changing runtime behavior.

## Technical Context

**Language/Version**: Python 3.12 (`>=3.12`) & GitHub-Flavored Markdown  
**Primary Dependencies**: No new dependencies; uses `unicodedata` (stdlib) for display-width verification, `py_compile`, and `pytest`  
**Storage**: 50 existing files (`README.md`, `docs/*.md`, `[1-6][0-9]_*.py`)  
**Testing**: 70-column display-width checker + `py_compile` + Markdown link/8-section/`.py`-ref checks + `uv run pytest -v`  
**Target Platform**: Classroom projector display (Ubuntu 26.10 & Windows 10)  
**Project Type**: Curriculum code & documentation formatting  
**Performance Goals**: Width verification completes in < 2 seconds  
**Constraints**: Preserve exact runtime behavior of all 24 `.py` scripts, all 8 guide sections in `docs/[1-6][0-9]_*.md`, all relative links, and all 45 unit tests  
**Scale/Scope**: 50 files (`README.md`, 25 `docs/*.md`, 24 `[1-6][0-9]_*.py`)

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — Directly improves projector legibility for beginner trainees.
- **II. Evidence-Based Decisions**: PASS — Baseline measured across all 50 files (`288` + `44` + `566` lines > 70 cols).
- **III. Authentic Implementation**: PASS — Preserves real runtime logic and valid verification gates.
- **IV. Pragmatic TDD**: PASS — Automated width checker + `py_compile` + `pytest` (45 tests).
- **V. Multilingual Standards**: PASS — Preserves Korean comments/guides and English identifiers.

## Implementation Phases

1. **Phase 1 — `README.md` 70-Column Reformatting**: Wrap prose, wrap `uv add` with `\`, convert wide folder/env/roadmap tables into clean <= 70-column category blocks while preserving all `docs/` links.
2. **Phase 2 — `docs/*.md` (25 Files) 70-Column Reformatting**: Reformat `docs/00` and `docs/11`–`docs/64` (wrapping prose, stacking ASCII diagrams, converting wide tables to <= 70-column lists) while preserving all 8 required sections and `.py` references.
3. **Phase 3 — `[1-6][0-9]_*.py` (24 Files) 70-Column Reformatting**: Wrap `#` comments, `# ===...` dividers (to 70 cols), docstrings, `print(...)` / `st.*(...)` strings, and long function calls across all 24 lesson scripts without changing runtime behavior.
4. **Phase 4 — Full Verification**: Run 70-column width checker (0 violations), `py_compile` (24 scripts), link/8-section/`.py`-ref checks, and `uv run pytest -v` (45 passed).
