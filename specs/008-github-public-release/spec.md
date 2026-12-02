# Feature Specification: History Sanitization & Public GitHub Repository Release

**Feature Branch**: `008-github-public-release`  
**Created**: 2026-12-02  
**Status**: Clarified  
**Input**: User description: "Remove git history for any files over 100MB while keeping them locally and gitignored, verify API keys and sensitive info are excluded from git history and tracking, add a safe .env.example template, and publish to a new public GitHub repository."

## Clarifications

### Session 2026-12-02

- Q: Should a safe `.env.example` template be committed in place of `.env`? → A: Yes—commit a safe `.env.example` template containing all 6 configuration keys (`GROQ_API_KEY`, `LLM_PROVIDER`, `GROQ_MODEL`, `GROQ_VISION_MODEL`, `OLLAMA_MODEL`, `OLLAMA_VISION_MODEL`) with placeholder values only.
- Q: What should the new public GitHub repository name be? → A: `rag-practice` under `Ezenitac-AiService` (`https://github.com/Ezenitac-AiService/rag-practice`).

## Repository Audit Findings

An initial read-only audit of the local git repository established:

1. **Large Blobs (> 100 MB)**: Zero blobs in git history currently exceed 100 MB (the largest historical blob is `2.13 MB`). However, an explicit > 100 MB history/working-tree guard must still be enforced before pushing.
2. **Sensitive Credentials (`.env`) — CRITICAL**: `.env` (containing `GROQ_API_KEY`) is present in earlier commits (`8b02efd9`, `d5e5de68`) and remains tracked in git even though `.env` is listed in `.gitignore`. Pushing as-is would expose the live API key publicly.
3. **GitHub CLI Readiness**: No git remote is configured yet; `gh` CLI is authenticated as `Ezenitac-AiService` with `repo` scope.
4. **GitHub GFM Korean Markdown Rendering Defects (Post-Push Convergence Finding)**:
   - `README.md` lines 21–28 open an indented `  ```bash` fence inside a list item, but lines 24–27 (`uv add ...`) drop to 0-space indentation, causing CommonMark to close the list/fence early and making line 28 (`  ``` `) open a new fence that swallows lines 29–52 as a raw code block on GitHub.
   - `README.md` lines 87–159 use nested `****XX**...**` (4-asterisk) syntax across all 24 roadmap items, violating CommonMark's multiple-of-3 / flanking delimiter rules and rendering literal `****` on GitHub.
   - Four lesson guides (`docs/11_환경설정과_LLM단독호출.md`, `docs/13_임베딩_벡터변환.md`, `docs/15_FAISS_벡터DB.md`, `docs/53_멀티모달_Vision_기초.md`) place a Korean particle immediately after punctuation + closing `**` (e.g., `**"왜 RAG가 필요한가?"**를`, `**벡터 DB(FAISS)**를`), which fails CommonMark right-flanking delimiter rules and exposes literal `**`.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Purge Sensitive Files & Verify Zero >100MB Blobs in History (Priority: P1)

As the repository maintainer, I want `.env` (and any > 100 MB files if present) completely removed from all git commit history and untracked from git while preserving the local `.env` file on disk, keeping `.gitignore` protection intact, and adding `.env.example` for trainees.

**Why this priority**: Publishing a public repository with `.env` in commit history would immediately leak the live API key.

**Independent Test**: Searching all git history for `.env`, secret key patterns (`gsk_`, `sk-`, etc.), and blobs > 100 MB returns zero matches, while local `.env` remains intact on disk and `.env.example` contains placeholders only.

**Acceptance Scenarios**:

1. **Given** `.env` currently tracked and present in earlier commits, **When** history sanitization runs, **Then** `.env` is absent from every commit and ref in git history, absent from `git ls-files`, present in `.gitignore`, and still present untouched on local disk.
2. **Given** any blob > 100 MB in git history or untracked working tree, **When** pre-publish checks run, **Then** history contains zero blobs > 100 MB and `.gitignore` excludes any > 100 MB local files while preserving them on disk.
3. **Given** trainees cloning the public repo, **When** they inspect the root directory, **Then** `.env.example` provides all 6 configuration keys with safe placeholder values only.

---

### User Story 2 - Clean Secret & Large-File Pre-Flight Scan + Public GitHub Release (Priority: P2)

As the repository maintainer, I want an automated pre-publish audit (verifying zero secrets across all commits and working files, zero blobs > 100 MB, and passing tests) followed by creating and pushing to the new public GitHub repository `rag-practice`.

**Why this priority**: Ensures the public repository is safe, clean, and ready for trainees to clone immediately.

**Independent Test**: Pre-flight verification passes with 0 secret/size violations, `https://github.com/Ezenitac-AiService/rag-practice` is created as a public repo, and `main` is pushed cleanly.

**Acceptance Scenarios**:

1. **Given** sanitized git history and clean working tree, **When** creating the new public GitHub repository `rag-practice`, **Then** the repository is created under `Ezenitac-AiService` and `main` is pushed cleanly.

---

### User Story 3 - GitHub GFM Korean Markdown Rendering Integrity (Priority: P2)

As the repository maintainer, I want `README.md` and all `docs/*.md` lesson guides to render cleanly under GitHub Flavored Markdown (GFM / CommonMark) with Korean particles, parentheses, quotes, and code fences, and to be protected by an automated regression check before pushing.

**Why this priority**: Broken code fences and raw `****` / `**` delimiters on the public GitHub repository landing page directly degrade readability for trainees.

**Independent Test**: Running the automated Markdown GFM lint check across `README.md` and `docs/*.md` passes with 0 fence-indentation errors, 0 `*{3,}` multi-asterisk sequences, and 0 CommonMark punctuation+`**`+word flanking failures.

**Acceptance Scenarios**:

1. **Given** `README.md` on GitHub, **When** rendering Section 1 (`Quick Start`) and Section 3 (`Learning Roadmap`), **Then** the `uv add` code block closes cleanly without swallowing Section 1.2, and all 24 roadmap items render bold titles without literal `****` or `**`.
2. **Given** Korean prose in `docs/*.md` where bold text ends with punctuation (`)`, `"`, `` ` ``) immediately followed by a Korean particle, **When** rendered on GitHub GFM, **Then** emphasis renders cleanly using GFM-safe `<strong>...</strong>` tags without exposing raw `**`.
3. **Given** any future edits to `README.md` or `docs/*.md`, **When** `uv run pytest -v` executes, **Then** automated Markdown GFM lint tests catch CommonMark Korean rendering regressions offline.

---

### Edge Cases

- What happens if rewriting git history removes `.env` from the working tree? Back up `.env` safely to memory/outside git before rewriting history and restore it locally immediately after, verifying `git ls-files .env` is empty.
- What happens if `.agents/skills/developing-with-streamlit` or `.claude/skills/developing-with-streamlit` untracked symlinks exist in the working tree? Leave them untracked or check `.gitignore` so they do not pollute the public release unexpectedly.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: All commits and refs in git history MUST be audited and rewritten so `.env` (and any file > 100 MB) is completely purged from git history.
- **FR-002**: Local `.env` (and any local > 100 MB files) MUST remain intact on disk and MUST be listed in `.gitignore` and excluded from `git ls-files`.
- **FR-003**: A safe `.env.example` template with all 6 configuration keys and placeholder values MUST be committed.
- **FR-004**: All commits and tracked files MUST be scanned for API key patterns (`gsk_`, `sk-`, etc.) with zero real secrets present.
- **FR-005**: Existing automated checks (`uv run pytest -v`, `py_compile -W error`) MUST pass after history sanitization.
- **FR-006**: A new public GitHub repository named `rag-practice` MUST be created under `Ezenitac-AiService` and `main` pushed once all pre-publish security and size gates pass.
- **FR-007**: `README.md` MUST maintain consistent indentation inside list-scoped fenced code blocks (or place multi-line command blocks at top level) so no subsequent prose is swallowed into a code block under CommonMark/GFM.
- **FR-008**: `README.md` and `docs/*.md` MUST NOT contain `*{3,}` multi-asterisk sequences or CommonMark right-flanking failures (`punctuation + ** + Korean/word character`); Korean particle boundaries after punctuation-ending bold spans MUST use GFM-safe `<strong>...</strong>` tags or restructured phrasing.
- **FR-009**: An automated offline test in `tests/` MUST verify `README.md` and `docs/*.md` against CommonMark/GFM fence-indentation, `*{3,}`, and punctuation+`**`+word regressions, and `main` MUST be pushed to `origin` after passing.

### Key Entities

- **Sanitized Git History**: Rewritten commit graph containing zero `.env` / secret blobs and zero > 100 MB blobs.
- **Public GitHub Remote (`rag-practice`)**: Newly created public repository on GitHub receiving the clean `main` branch.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `git log --all -- .env` returns 0 commits, `git ls-files .env` returns empty, local `.env` remains intact on disk, and `.env.example` is committed.
- **SC-002**: `git rev-list --objects --all` contains 0 blobs > 100 MB (`104,857,600` bytes).
- **SC-003**: Secret pattern scan across all commits and tracked files returns 0 real API keys.
- **SC-004**: `uv run pytest -v` passes (`49+` tests, all passing) and `https://github.com/Ezenitac-AiService/rag-practice` is live with `main` pushed.
- **SC-005**: Markdown GFM lint tests pass with 0 violations across all 26 Markdown files (`README.md` + 25 `docs/*.md`), and the updated `main` is pushed to `Ezenitac-AiService/rag-practice`.

## Assumptions

- No remote repository has been pushed yet (`git remote -v` is currently empty), so rewriting local git history has zero impact on external collaborators.
- The user's `gh` CLI session (`Ezenitac-AiService`) has permission to create public repositories.
