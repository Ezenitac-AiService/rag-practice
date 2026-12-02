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

### Key Entities

- **Sanitized Git History**: Rewritten commit graph containing zero `.env` / secret blobs and zero > 100 MB blobs.
- **Public GitHub Remote (`rag-practice`)**: Newly created public repository on GitHub receiving the clean `main` branch.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `git log --all -- .env` returns 0 commits, `git ls-files .env` returns empty, local `.env` remains intact on disk, and `.env.example` is committed.
- **SC-002**: `git rev-list --objects --all` contains 0 blobs > 100 MB (`104,857,600` bytes).
- **SC-003**: Secret pattern scan across all commits and tracked files returns 0 real API keys.
- **SC-004**: `uv run pytest -v` passes (`49/49`) and `https://github.com/Ezenitac-AiService/rag-practice` is live with `main` pushed.

## Assumptions

- No remote repository has been pushed yet (`git remote -v` is currently empty), so rewriting local git history has zero impact on external collaborators.
- The user's `gh` CLI session (`Ezenitac-AiService`) has permission to create public repositories.
