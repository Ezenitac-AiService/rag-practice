# Implementation Plan: History Sanitization & Public GitHub Repository Release

**Branch**: `008-github-public-release` | **Date**: 2026-12-02 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/008-github-public-release/spec.md)

## Summary

Safely back up local `.env`, purge `.env` (and any > 100 MB blobs) from all git commit history via `uvx git-filter-repo --force --invert-paths --path .env --strip-blobs-bigger-than 100M`, restore local `.env` on disk (protected by `.gitignore`), ignore local `.venv` skill symlinks, commit `.env.example`, run pre-flight secret (`gsk_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|gh[op]_[A-Za-z0-9]{20,}`), > 100 MB blob, and `pytest` checks, and publish `main` to `Ezenitac-AiService/rag-practice`.

## Technical Context

**Tools**: `git`, `uvx git-filter-repo`, `gh` CLI (`Ezenitac-AiService`), `pytest`  
**Target Remote**: `https://github.com/Ezenitac-AiService/rag-practice` (`--public`)  
**Constraints**: NEVER print or commit live API keys; keep local `.env` intact on disk; keep `0` blobs > 100 MB in history; pass all `pytest` tests (`49+`) before pushing

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — `.env.example` gives trainees an immediately usable template.
- **II. Evidence-Based Decisions**: PASS — Verified `.env` in `8b02efd9`/`d5e5de68`, `0` > 100 MB blobs, and `gh` auth status.
- **III. Authentic Implementation**: PASS — Real git history rewrite and live secret/size scan.
- **IV. Pragmatic TDD**: PASS — Re-runs `uv run pytest -v` (49 tests) after history rewrite.
- **V. Multilingual Standards**: PASS — Korean commit messages and explanations, English specs/plans.

## Implementation Phases

1. **Phase 1 — Safe `.env` Backup & `git-filter-repo` History Purge**: Back up `.env` outside repo, clean dirty `.env`, run `uvx git-filter-repo --force --invert-paths --path .env --strip-blobs-bigger-than 100M`, run `reflog expire` + `git gc`, restore local `.env`.
2. **Phase 2 — `.env.example`, `.gitignore` Symlink Exclusion & Commit**: Add `.agents/skills/developing-with-streamlit` and `.claude/skills/developing-with-streamlit` to `.gitignore`, create and commit `.env.example` (ensuring `.env` stays untracked and ignored).
3. **Phase 3 — Pre-Flight Security, Size & Test Verification**: Verify `git log --all -- .env` is empty, `0` blobs > 100 MB, `0` secret token matches across all historical blobs, and `uv run pytest -v` (`49 passed`).
4. **Phase 4 — Public GitHub Repository Creation & Push**: Create `Ezenitac-AiService/rag-practice` (`--public`) via `gh repo create` and push `main`.
5. **Phase 5 — GitHub GFM Korean Markdown Sanitization & Regression Gate**:
   - Align `README.md` list-indented fenced code block (`L21`–`L28`) so all lines inside the fence share the 2-space list indent, preventing CommonMark fence inversion.
   - Replace all 24 nested `****XX**...**` roadmap markers (`L87`–`L159`) in `README.md` with clean single-level `**XX단계 (...)**` bold syntax.
   - Convert CommonMark right-flanking failures (`punctuation + ** + Korean particle`) in `docs/11_환경설정과_LLM단독호출.md`, `docs/13_임베딩_벡터변환.md`, `docs/15_FAISS_벡터DB.md`, and `docs/53_멀티모달_Vision_기초.md` to GFM-safe `<strong>...</strong>` tags.
   - Add `tests/test_markdown_gfm.py` to enforce fence-indentation balance, zero `*{3,}`, and zero `punctuation + ** + word` regressions across `README.md` and `docs/*.md`, re-run `uv run pytest -v`, and push `main` to `origin`.
