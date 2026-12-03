# Feature Specification: Lesson Introduction Mermaid Diagrams

**Feature Branch**: `009-docs-intro-mermaid`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: User description: "교안 중 마크다운 문서들의 첫 도입에 각 실습 단계를 잘 설명하는 머메이드 도표를 작성하는 스펙"

## Clarifications

### Session 2026-12-03

- Q: 각 교안(`11`~`64`)의 `## 개념 설명` 섹션에 이미 들어 있는 기존 ASCII 텍스트 다이어그램(```` ```text ````)은 어떻게 처리할까요? → A: 기존 `## 개념 설명` 내 ```` ```text ```` 다이어그램을 그대로 유지하고, 상단 도입부에 Mermaid 도표를 추가한다.
- Q: 각 교안 상단 도입부에 Mermaid 도표를 배치할 때, 도표 주변에 별도의 소제목이나 안내 문구를 함께 넣을까요? (FR-002) → A: 별도 소제목이나 캡션 없이 `# 제목` 및 메타 라인 바로 아래, 첫 `##` 제목 직전에 ` ```mermaid ` 블록만 단독 배치한다.
- Q: `11`~`64`단계 도입부 Mermaid 도표에서 이전 단계와의 연결(선행 결과물)은 어느 수준까지 표현할까요? → A: 본 단계의 핵심 입력→처리→출력(4~10개 노드) 중심으로 그리되, 이전 단계 산출물이 직접 이어지는 경우에만 출발·기반 노드로 포함한다.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - First-Glance Visual Overview in Every Lesson Introduction (Priority: P1)

As a non-CS-major vocational trainee opening any lesson document in `docs/`, I want to see a clear, beginner-friendly visual diagram right at the top introduction of the document so that I can grasp what this step builds, what inputs it takes, and what outputs it produces before reading detailed prose or running code.

**Why this priority**: Delivering an immediate visual mental model at the entry point of every lesson directly reduces cognitive load for non-CS beginners and provides standalone value even before deeper curriculum refinements.

**Independent Test**: Open any lesson document in `docs/` (including `00` and `11`–`64`) in a GitHub-compatible Markdown viewer and verify that a visual Mermaid diagram appears in the top introduction section before the learning objectives or prerequisite summary, and accurately depicts that specific step's end-to-end flow.

**Acceptance Scenarios**:

1. **Given** a trainee opens any of the 25 lesson documents in `docs/`, **When** they view the top introduction area immediately following the document title and lesson metadata line, **Then** they see a single, self-contained Mermaid diagram illustrating that lesson's workflow or architecture.
2. **Given** a trainee reads the diagram labels in Korean, **When** technical concepts (e.g., embedding, vector store, fallback, Vision, TTS) appear, **Then** the diagram uses plain, beginner-accessible Korean descriptions alongside recognizable step terms so no prior computer science background is required to understand the flow.

---

### User Story 2 - Step-Specific Pedagogical Clarity & Curriculum Continuity (Priority: P2)

As an instructor or learner progressing sequentially from step `00` through `64`, I want each introduction diagram to faithfully represent the unique concepts, data flow, and incremental additions of that specific step—clearly distinguishing what is carried over from prior steps versus what is newly introduced—so that learners understand how each lesson fits into the overall 6-category curriculum.

**Why this priority**: Generic or copy-pasted diagrams would confuse learners across 24 progressive labs; tailoring each diagram to its actual script behavior and prerequisite progression ensures pedagogical accuracy.

**Independent Test**: Compare the introduction Mermaid diagram of any lesson (`11`–`64`) against its corresponding `## 앞 단계에서 이어받는 것`, `## 학습 목표`, and Python lab script behavior to verify that every node and edge matches the real step logic without invented components.

**Acceptance Scenarios**:

1. **Given** step `00` (`00_설치와_환경점검.md`), **When** a learner views its introduction diagram, **Then** it illustrates environment setup (`uv`, `.env`), the 2-way cloud-to-local fallback structure, and local model preparation rather than a RAG query pipeline.
2. **Given** any lab lesson (`11`–`64`), **When** a learner compares consecutive steps within a category (e.g., `31` → `32` → `33` → `34` or `61` → `62` → `63` → `64`), **Then** each diagram clearly highlights the new capability added in that step and how data flows through it.
3. **Given** a multi-mode capstone lesson (such as `64_음성지원_통합_RAG_챗봇.md`), **When** a learner views its introduction diagram, **Then** all major branches (e.g., category document RAG mode and wine sommelier Vision mode converging on Korean TTS output) are clearly represented without visual clutter.

---

### User Story 3 - Clean GitHub GFM Rendering & Regression Safety (Priority: P3)

As a course maintainer publishing the repository on GitHub, I want every introduction Mermaid diagram to render cleanly on GitHub without syntax errors, unclosed fences, or Korean punctuation delimiter breaks, so that learners browsing online never encounter raw broken code blocks or parser error banners.

**Why this priority**: Broken Mermaid syntax or GFM fence errors on GitHub would completely defeat the visual learning aid and violate the project's existing Markdown GFM quality gate.

**Independent Test**: Validate all 25 `docs/*.md` files against Mermaid syntax rules and the repository's existing GFM Korean Markdown test suite, confirming zero syntax errors, zero unclosed fences, and full compliance with existing GFM rules.

**Acceptance Scenarios**:

1. **Given** any lesson document with an introduction Mermaid block, **When** it is rendered by a GitHub-compatible GFM and Mermaid renderer, **Then** the diagram renders as a graphic without Mermaid parse error messages.
2. **Given** Korean labels containing parentheses, slashes, colons, or quotes inside Mermaid nodes, **When** the diagram source is parsed, **Then** node labels are properly quoted or escaped so special characters do not break Mermaid node syntax.
3. **Given** the updated `docs/*.md` files, **When** the repository's Markdown GFM regression checks run, **Then** all existing GFM checks (list-scoped fence indentation, no `*{3,}`, no flanking `**` failures) continue to pass with zero regressions.

---

### Edge Cases

- **Special Characters in Korean Labels**: Korean node labels frequently include parentheses `(예: FAISS)`, slashes `(Groq/Ollama)`, backticks, or quotation marks. Unquoted parentheses or quotes inside Mermaid node brackets (`A[텍스트 (설명)]`) cause Mermaid parse errors unless properly quoted (`A["텍스트 (설명)"]`).
- **Diagram Complexity & Readability**: Capstone lessons (e.g., `44`, `54`, `64`) involve multiple branches and tools. Diagrams MUST stay concise (target 4–10 nodes) so they fit cleanly on both desktop and laptop viewports without requiring tiny unreadable text.
- **Coexistence with Existing `## 개념 설명` Diagrams**: Most `docs/*.md` files already contain a short ```` ```text ```` ASCII diagram under `## 개념 설명`. All existing ```` ```text ```` diagrams under `## 개념 설명` MUST be preserved untouched, while the new introduction Mermaid diagram is added at the top introduction as a complementary visual overview.
- **Step `00` Structural Difference**: `00_설치와_환경점검.md` does not have a `## 앞 단계에서 이어받는 것` section and starts directly with `## 학습 목표` after `# 00. 설치와 환경 점검`. The placement rule MUST handle both `00` and `11`–`64` consistently.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Every Markdown lesson document in `docs/` (all 25 files: `00_설치와_환경점검.md` and `11_*` through `64_*`) MUST include exactly one introduction Mermaid diagram block (` ```mermaid ... ``` `) in its top introduction area.
- **FR-002**: The introduction Mermaid diagram MUST be positioned as a standalone ` ```mermaid ... ``` ` block (with no extra wrapper subheading or caption) immediately after the document title (`# ...`) and any top-level lesson metadata lines (such as `실습 파일: ...`), and immediately before the first `##` section heading (`## 앞 단계에서 이어받는 것` for `11`–`64`, or `## 학습 목표` for `00`).
- **FR-003**: Each diagram MUST accurately reflect the actual concepts, inputs, processing, and outputs of its corresponding lesson document and lab script (without fabricating non-existent features), focusing on the current step's core flow and including a prior-step artifact node only when that artifact directly serves as an input or foundation for the current step.
- **FR-004**: Diagram node labels, edge labels, and titles MUST be written in clear, beginner-friendly Korean (with standard technical acronyms such as `LLM`, `RAG`, `PDF`, `FAISS`, `TTS`, `UI` retained where taught in the lesson).
- **FR-005**: Each diagram MUST use a standard GitHub-supported Mermaid diagram type (such as `flowchart LR`, `flowchart TD`, or `sequenceDiagram`) and remain visually concise (target 4–10 nodes) so beginners can scan it in seconds.
- **FR-006**: All Mermaid node and edge labels containing special characters (such as parentheses, colons, quotes, or brackets) MUST be properly quoted/formatted according to Mermaid syntax rules so they render without parse errors on GitHub.
- **FR-007**: All modified `docs/*.md` files MUST remain 100% compliant with the repository's GitHub Flavored Markdown (GFM) Korean rendering rules (no unclosed fences, no `*{3,}`, no flanking emphasis failures).
- **FR-008**: Automated verification checks MUST validate that all 25 `docs/*.md` files contain a valid, properly positioned, syntactically sound introduction Mermaid block alongside existing GFM checks.

### Key Entities

- **Lesson Document (`docs/*.md`)**: One of 25 Markdown instructional guides (`00` setup guide plus `11`–`64` step-by-step lab guides) containing a title, optional metadata line, top introduction, learning objectives, concept explanation, and practice steps.
- **Introduction Mermaid Diagram**: A fenced `mermaid` code block placed at the top introduction of a lesson document that visually summarizes the lesson's architecture, workflow, or step-to-step progression.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of lesson documents in `docs/` (25 out of 25 files) contain a syntactically valid introduction Mermaid diagram positioned in the top introduction area before the first `##` heading.
- **SC-002**: 100% of introduction Mermaid diagrams pass automated structural and syntax validation (proper `mermaid` fence closure, supported diagram header, balanced/quoted node delimiters, and zero HTML tags or unsupported diagram types) with 0 failures.
- **SC-003**: All existing repository automated tests and Markdown GFM regression checks pass without any failures or skipped assertions after adding the diagrams.
- **SC-004**: Each of the 25 diagrams uses step-specific Korean labels that correspond directly to that lesson's documented learning goals and workflow (0 generic placeholder diagrams).

## Assumptions

- Target readers view the lesson documents primarily on GitHub web UI and standard GFM-compatible Markdown previewers (such as VS Code or Antigravity preview), which natively render ` ```mermaid ` blocks.
- Placing the diagram directly below the H1 title and metadata line (before the first `##` heading) satisfies "the first introduction of each markdown lesson document" cleanly without requiring an extra wrapper heading.
- Existing ```` ```text ```` blocks inside `## 개념 설명` are intentionally preserved untouched as inline text-mode references, while the top Mermaid diagram serves as the visual first-glance introduction.
- Automated verification can validate Mermaid fence structure, placement, supported diagram types, and common GitHub/Mermaid syntax pitfalls offline without requiring live browser rendering for every file, while optional manual/browser spot-checks can confirm visual appearance.
