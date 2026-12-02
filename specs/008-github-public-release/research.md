# Phase 0 Research: History Sanitization & Public GitHub Release

**Feature**: `008-github-public-release`  
**Date**: 2026-12-02

## 1. History Audit Findings

- **Large Blobs (> 100 MB)**: `git rev-list --objects --all` confirmed **0** blobs >= 100 MB (largest historical blob is `2.13 MB`).
- **Sensitive `.env` Exposure**: `.env` is present in commits `8b02efd9` and `d5e5de68` and remains tracked in git (`git ls-files .env` -> `.env`).
- **GitHub CLI**: `gh` is authenticated as `Ezenitac-AiService` with `repo` scope; `git remote -v` is currently empty.

## 2. Sanitization & Safety Strategy

1. **Back up local `.env`** to a temporary file outside the repository before rewriting history, clean dirty `.env` (`git checkout -- .env`), restore `.env` to disk immediately afterward, and remove the temporary backup.
2. **Rewrite all refs using `git-filter-repo`** (GitHub's recommended replacement for deprecated `git filter-branch`): `uvx git-filter-repo --force --invert-paths --path .env --strip-blobs-bigger-than 100M`, followed by `git reflog expire --expire=now --all` and `git gc --prune=now --aggressive`.
3. **Commit `.env.example` & ignore local `.venv` skill symlinks**: Add placeholder `.env.example` and add `.agents/skills/developing-with-streamlit` and `.claude/skills/developing-with-streamlit` to `.gitignore` so broken `.venv` symlinks are not published.
4. **Pre-Flight Security & Size Gate**: Verify `git log --all -- .env` is empty, `git ls-files .env` is empty, 0 blobs >= 100 MB exist in `git rev-list --objects --all`, and 0 real secret patterns (`gsk_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|gh[op]_[A-Za-z0-9]{20,}`) appear in any historical blob.
5. **Create & Push Public Repo**: `gh repo create rag-practice --public --source=. --remote=origin --push`.
