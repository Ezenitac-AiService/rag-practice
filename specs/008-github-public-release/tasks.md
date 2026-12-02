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

- [x] T001 [US1] Back up local `.env` to `/tmp/27_RAG_env_backup`, clean dirty `.env` (`git checkout -- .env`), and confirm `.env` is listed in `.gitignore`
- [x] T002 [US1] Rewrite all git history with `uvx git-filter-repo --force --invert-paths --path .env --strip-blobs-bigger-than 100M`, expire reflogs, and run `git gc --prune=now --aggressive`
- [x] T003 [US1] Restore local `.env` from `/tmp/27_RAG_env_backup` (deleting the temp backup immediately) and verify `git log --all -- .env` is empty, `git ls-files .env` is empty, and `.env` exists on disk
- [x] T004 [US1] Add local `.venv` skill symlinks (`.agents/skills/developing-with-streamlit`, `.claude/skills/developing-with-streamlit`) to `.gitignore`, create `.env.example` with safe placeholder values for all 6 keys, and commit along with `specs/008-github-public-release/`

---

## Phase 2: User Story 2 - Pre-Flight Security/Size Gates & Public GitHub Release (Priority: P2)

**Goal**: Run full secret, >100MB blob, syntax, and test gates, then create and push `Ezenitac-AiService/rag-practice`.

- [x] T005 [US2] Scan all git historical blobs and tracked files for real secret token patterns (`gsk_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|gh[op]_[A-Za-z0-9]{20,}`) and verify 0 matches
- [x] T006 [US2] Verify `git rev-list --objects --all` contains 0 blobs >= 100 MB (`104,857,600` bytes) and check `git status` shows no unintended tracked secrets or large files
- [x] T007 [US2] Run `uv run python -W error -m py_compile [1-6][0-9]_*.py` and `uv run pytest -v` (`49 passed`) after history rewrite
- [x] T008 [US2] Create public GitHub repository `rag-practice` (`gh repo create rag-practice --public --source=. --remote=origin --push`) under `Ezenitac-AiService` and verify live repo URL and visibility

---

## Phase 3: Convergence - GitHub GFM Korean Markdown Rendering & Regression Gate

**Goal**: Fix CommonMark/GFM Korean Markdown rendering defects in `README.md` and `docs/*.md`, add an automated offline lint test in `tests/`, verify all tests pass, and push `main` to `origin`.

- [x] T009 [US3] Add `tests/test_markdown_gfm.py` verifying zero unclosed/mis-indented fenced code blocks, zero `*{3,}` multi-asterisks, and zero `punctuation + ** + word` flanking failures across `README.md` and `docs/*.md` (confirming initial Red failure on existing defects) per `FR-009` and `SC-005`
- [x] T010 [US3] Fix `README.md` list-indented code fence (`L21`–`L28`) indentation so `uv add` lines stay inside the list fence, and replace all 24 `****XX**...**` roadmap markers (`L87`–`L159`) with `**XX단계 (...)**` per `FR-007` and `FR-008`
- [x] T011 [P] [US3] Replace CommonMark right-flanking `punctuation + ** + Korean particle` patterns with GFM-safe `<strong>...</strong>` tags in `docs/11_환경설정과_LLM단독호출.md` (`L9`), `docs/13_임베딩_벡터변환.md` (`L9`), `docs/15_FAISS_벡터DB.md` (`L9`), and `docs/53_멀티모달_Vision_기초.md` (`L16`) per `FR-008`
- [x] T012 [US3] Run `uv run python -W error -m py_compile [1-6][0-9]_*.py` and `uv run pytest -v` and confirm all tests pass (`49` existing + new Markdown GFM tests) per `FR-009`
- [x] T013 [US3] Commit Markdown fixes and regression tests with a Korean commit message and push `main` to `origin` (`Ezenitac-AiService/rag-practice`) per `FR-009` and `SC-005`
