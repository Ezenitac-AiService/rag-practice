---

description: "Task list for history sanitization, .env.example, and public GitHub release"
---

# Tasks: History Sanitization & Public GitHub Release (`rag-practice`)

**Input**: Design documents from `/specs/008-github-public-release/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: User story label (`US1`, `US2`)

---

## Phase 1: User Story 1 - Purge `.env` & Verify Zero >100MB Blobs (Priority: P1)

**Goal**: Completely purge `.env` from all git commit history and index while preserving local `.env` on disk, add `.env.example`, and verify 0 blobs > 100 MB.

- [ ] T001 [US1] Back up local `.env` to `/tmp/27_RAG_env_backup`, clean dirty `.env` (`git checkout -- .env`), and confirm `.env` is listed in `.gitignore`
- [ ] T002 [US1] Rewrite all git history with `uvx git-filter-repo --force --invert-paths --path .env --strip-blobs-bigger-than 100M`, expire reflogs, and run `git gc --prune=now --aggressive`
- [ ] T003 [US1] Restore local `.env` from `/tmp/27_RAG_env_backup` (deleting the temp backup immediately) and verify `git log --all -- .env` is empty, `git ls-files .env` is empty, and `.env` exists on disk
- [ ] T004 [US1] Add local `.venv` skill symlinks (`.agents/skills/developing-with-streamlit`, `.claude/skills/developing-with-streamlit`) to `.gitignore`, create `.env.example` with safe placeholder values for all 6 keys, and commit along with `specs/008-github-public-release/`

---

## Phase 2: User Story 2 - Pre-Flight Security/Size Gates & Public GitHub Release (Priority: P2)

**Goal**: Run full secret, >100MB blob, syntax, and test gates, then create and push `Ezenitac-AiService/rag-practice`.

- [ ] T005 [US2] Scan all git historical blobs and tracked files for real secret token patterns (`gsk_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|gh[op]_[A-Za-z0-9]{20,}`) and verify 0 matches
- [ ] T006 [US2] Verify `git rev-list --objects --all` contains 0 blobs >= 100 MB (`104,857,600` bytes) and check `git status` shows no unintended tracked secrets or large files
- [ ] T007 [US2] Run `uv run python -W error -m py_compile [1-6][0-9]_*.py` and `uv run pytest -v` (`49 passed`) after history rewrite
- [ ] T008 [US2] Create public GitHub repository `rag-practice` (`gh repo create rag-practice --public --source=. --remote=origin --push`) under `Ezenitac-AiService` and verify live repo URL and visibility
