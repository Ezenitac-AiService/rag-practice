# Feature Specification: README Alignment & Per-Lesson Instructor Guides (`docs/`)

**Feature Branch**: `004-readme-alignment`  
**Created**: 2026-12-02  
**Status**: Clarified  
**Input**: User description: "Audit whether README.md accurately reflects all lesson materials and workspace structure, and add per-lesson Korean instructor/trainee Markdown guides under docs/ modeled after 21_LLM_API/ollama/docs."

## Clarifications

### Session 2026-12-02

- Q: What granularity should the new `docs/` Markdown guides use? → A: 1:1 per-lesson guide files (`docs/11_*.md` through `docs/64_*.md`, 24 lesson guides) matching the 24 lesson scripts (`11`–`64`).
- Q: Should `docs/00_설치와_환경점검.md` be included and linked directly from `README.md`? → A: Yes—create `docs/00_설치와_환경점검.md` plus the 24 lesson guides (25 files total) and link each guide directly from the `README.md` roadmap table.
- Q: What filename convention should the 24 `docs/` guides follow? → A: Korean descriptive filenames matching the `ollama/docs` style (`docs/11_환경설정과_LLM단독호출.md` through `docs/64_음성지원_RAG챗봇.md`), with the corresponding `.py` script filename clearly stated at the top of each guide and linked from `README.md`.

## Audit Findings (Current `README.md` vs. Workspace Reality)

1. **Incomplete Environment Variable Documentation**: Code across lessons `11`–`64` reads six configuration variables (cloud API key, cloud text model, cloud vision model, local text model, local vision model, and provider selection mode), whereas `README.md` only documents four of them.
2. **Missing Workspace & Data Directory Map**: `README.md` does not summarize the repository layout—specifically bundled sample fixtures, pre-fetched encyclopedia snapshots, root tabular/PDF source files, helper modules, test suites, generated vector indexes, and audio outputs.
3. **Missing First-Run & Cross-Platform Trainee Guidance**: First-run model downloads (multilingual embedding model and local speech engine), offline/rate-limit fallback behavior, and OS-specific audio playback behavior are only partially mentioned.
4. **Missing Per-Lesson Instructor/Trainee Guides (`docs/`)**: Unlike the reference `ollama/docs/` structure, the repository currently has no dedicated per-lesson Markdown teaching guides (`00` setup + `11`–`64` lesson guides) with learning goals, conceptual diagrams, step-by-step verification tables, limitations leading to the next step, exercises, and troubleshooting tables.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Accurate Environment & Quick-Start Onboarding (Priority: P1)

As a new trainee or instructor setting up a fresh machine, I want `README.md` and `docs/00_설치와_환경점검.md` to document both cloning an existing project and initializing from scratch, all six environment configuration keys, and cross-platform local fallback setup, so I can run any lesson without guessing missing settings.

**Why this priority**: Setup friction blocks every subsequent lesson in the 24-stage curriculum.

**Independent Test**: Following only `README.md` and `docs/00_설치와_환경점검.md`, a trainee can identify every supported environment variable, its default value, and which lessons require external keys vs. run 100% locally.

**Acceptance Scenarios**:

1. **Given** a fresh trainee reading `README.md`, **When** they review the setup section, **Then** they see clear instructions for both existing-project sync and from-scratch initialization, along with all six environment variables and their defaults.
2. **Given** a trainee needing detailed OS-specific setup (Windows 10 / Ubuntu), **When** they open `docs/00_설치와_환경점검.md`, **Then** they find hardware criteria, local model setup, and verification commands.

---

### User Story 2 - Complete 6-Category Roadmap & Workspace Map (Priority: P2)

As a trainee progressing through the course, I want `README.md` to accurately reflect all 24 lessons (`11`–`64`), link each row directly to its `docs/` guide, show exact run commands, and provide a clear directory map of sample files, helper modules, and generated outputs.

**Why this priority**: Trainees need a single reliable portal connecting each lesson script to its teaching guide, data files, and generated artifacts.

**Independent Test**: Every lesson file, `docs/` guide, helper module, sample directory, and data file present in the workspace matches an entry in `README.md` with zero stale filenames or broken relative links.

**Acceptance Scenarios**:

1. **Given** the 24 lesson scripts (`11`–`64`) and 25 `docs/` files (`00` + `11`–`64`), **When** compared against `README.md`, **Then** every script name, role (`Base`, `Applied`, `Modular`), guide link, and run command matches 1:1.
2. **Given** the repository root and subdirectories, **When** a trainee reads the workspace structure section, **Then** they understand the purpose of bundled sample files, shared helper modules, test suites, backup originals, and generated runtime folders.

---

### User Story 3 - Per-Lesson Instructor & Trainee Markdown Guides (`docs/`) (Priority: P2)

As an instructor or trainee, I want a dedicated Korean Markdown teaching guide in `docs/` for every lesson (`11`–`64`) following a consistent pedagogical structure—previous-step recap, learning objectives, prerequisites, concept explanation, step-by-step lab & verification table, current-step limitations linking to the next guide, practice exercises, and a troubleshooting table.

**Why this priority**: Dedicated per-lesson guides reduce cognitive load during live instruction and self-study without bloating `README.md` or source code comments.

**Independent Test**: Every guide (`docs/11_*.md`–`docs/64_*.md`) contains all required pedagogical sections, accurately reflects the actual behavior and file paths of its corresponding `*.py` script, and links cleanly to its adjacent guides.

**Acceptance Scenarios**:

1. **Given** any lesson script `NN_*.py` (`11`–`64`), **When** opening its corresponding `docs/NN_*.md` guide, **Then** the guide accurately states the script filename, data inputs, key concepts, run command, expected behavior, and limitation leading to the next step.
2. **Given** a trainee encountering a common error (missing API key, missing local model, `.ppt` format, oversized image, empty input), **When** checking the guide's troubleshooting table, **Then** they find the symptom and actionable fix matching the script's real error handling.

---

### User Story 4 - First-Run Expectations & Testing Guide (Priority: P3)

As a trainee or instructor running labs on Windows 10 or Ubuntu, I want `README.md` to explain first-run model downloads, offline/fallback behavior, and how to run automated verification checks (unit tests vs. live integration tests).

**Why this priority**: Clear expectations prevent trainees from mistaking one-time model downloads or deliberate refusals for software crashes.

**Independent Test**: Reading `README.md` answers what happens on first run and provides working commands for syntax checks and offline unit tests.

**Acceptance Scenarios**:

1. **Given** an instructor verifying the lab environment before class, **When** they follow the testing section in `README.md`, **Then** they can run offline unit tests separately from live integration tests and syntax-check all 24 lessons.

---

### Edge Cases

- What happens if `README.md` or `docs/` references optional or gitignored runtime directories? They must clearly distinguish pre-bundled files from runtime-generated directories.
- What happens if a `docs/` guide links to the next or previous guide across category boundaries (e.g., `15` → `21`, `23` → `31`, `34` → `41`, `44` → `51`, `54` → `61`)? All relative links between consecutive guides must resolve without broken paths.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `README.md` MUST accurately reflect all 24 lesson scripts (`11`–`64`) grouped into the 6 thematic categories (`10`s–`60`s), explicitly marking each lesson's role (`Base`, `Applied`, `Modular`), exact execution command, and direct link to its `docs/` guide.
- **FR-002**: `README.md` MUST document all six environment configuration keys actually read by the codebase (`GROQ_API_KEY`, `GROQ_MODEL`, `GROQ_VISION_MODEL`, `OLLAMA_MODEL`, `OLLAMA_VISION_MODEL`, `LLM_PROVIDER`) with their defaults and fallback behavior.
- **FR-003**: `README.md` MUST include a repository structure overview covering lesson scripts, `docs/` guides, shared helper modules, test suites, bundled sample files, pre-fetched encyclopedia data, root source documents, backup originals, and runtime-generated directories.
- **FR-004**: `README.md` MUST document both existing-repository dependency sync and from-scratch project initialization, including Python version requirements.
- **FR-005**: `README.md` MUST document cross-platform runtime notes and workspace verification (syntax verification across all 24 lessons, offline unit test execution, and live integration test separation).
- **FR-006**: `docs/` MUST contain `00_설치와_환경점검.md` plus 24 per-lesson Korean Markdown guides (`11_*.md`–`64_*.md`, 25 files total) matching each lesson script 1:1.
- **FR-007**: Each lesson guide (`docs/11_*.md`–`docs/64_*.md`) MUST follow the structured pedagogical template (`앞 단계에서 이어받는 것`, `학습 목표`, `사전 준비`, `개념 설명`, `단계별 실습`, `이번 단계의 한계 → 다음 단계`, `확인 문제와 응용 과제`, `문제 해결`) and accurately match the actual implementation of its corresponding `.py` file.
- **FR-008**: All relative Markdown links in `README.md` and across `docs/*.md` MUST resolve to existing files in the repository with zero broken links or stale stage numbers (`01`–`18`, `16a`/`16b`, excluding historical `backup/` mentions).

### Key Entities

- **Curriculum Roadmap Entry**: Maps a two-digit lesson ID, script filename, guide link (`docs/NN_*.md`), category, pedagogical role, and exact run command.
- **Lesson Teaching Guide (`docs/NN_*.md`)**: Structured Korean instructional Markdown file paired 1:1 with a lesson script (`NN_*.py`).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of lesson scripts (`11`–`64`), helper modules, sample directories, and environment variables in the repository are accurately represented in `README.md`.
- **SC-002**: All 25 `docs/*.md` files (`00` + `11`–`64`) exist, contain every required pedagogical section, and match their corresponding script's real behavior and paths.
- **SC-003**: 100% of relative Markdown links in `README.md` and `docs/*.md` resolve to existing files, and zero stale stage numbers appear.

## Assumptions

- `README.md` and `docs/*.md` are written in clear, beginner-friendly Korean per Constitution v1.1.3; `specs/` artifacts remain in English.
- Existing lesson scripts (`11`–`64`), `rag_helpers/`, and `tests/` do not need functional code changes.
