# Feature Specification: Curriculum Self-Evaluation Integration, Numeric Formatting Clarity & Cassette Maintenance

**Feature Branch**: `014-rag-eval-curriculum-polish`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: User description: "분석 보고서의 보완 권장 내용을 수용해서 스펙 작성"

## Clarifications

### Session 2026-12-03

- Q: 학습자·강사용 RAG Triad 자가 평가 기능(`FR-001`)은 어떤 형태로 제공하는 것이 가장 적합할까요? → A: 기존 웹 RAG 챗봇 실습 화면 내부에 접이식(Expander) 자가 평가 패널로 제공 (오프라인 샘플 체험 + 실시간 답변 점검 겸용)
- Q: 녹화 카세트 주기적 갱신 절차(`FR-004`)는 문서화된 운영 가이드만 제공할까요, 아니면 자동 갱신·검증 보조 기능까지 포함할까요? → A: 단계별 운영 가이드 문서 + 비밀정보 제거 체크리스트 및 기존 오프라인 검증 명령 제공 (문서 중심)

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Learner-Facing RAG Self-Evaluation & Upgrade Guidance (Priority: P1)

As an instructor or learner running curriculum RAG exercises, I want a lightweight, optional self-evaluation view or script that checks whether a generated answer is grounded in retrieved context and points to the relevant next curriculum stage when a gap occurs, so that learners experience how RAG quality is measured and understand why later stages exist.

**Why this priority**: Connecting the automated Triad evaluation directly to learner-facing exercises turns abstract test gates into an actionable learning feedback loop without complicating beginner scripts.

**Independent Test**: Run the self-evaluation helper or demo against both a grounded curriculum answer and an ungrounded/refusal answer, and verify it displays clear Korean Triad status and upgrade guidance.

**Acceptance Scenarios**:

1. **Given** a retrieved document context, a user query, and a grounded answer, **When** a learner or instructor triggers the self-evaluation check, **Then** the output confirms all three RAG Triad legs passed in plain Korean.
2. **Given** a retrieved context and an ungrounded or incomplete answer, **When** the self-evaluation check runs, **Then** the output identifies which Triad leg failed (`Context Relevance`, `Groundedness`, or `Answer Relevance`) and recommends the corresponding curriculum stage for improvement.

---

### User Story 2 - Clear Pedagogical Guidance on Tabular Numeric Formatting (Priority: P2)

As a non-CS-major learner following the tabular car-price exercises, I want clear Korean explanations in the lesson materials noting that raw numeric values in source tables (e.g., `4086000`) may appear with thousand-separator commas in generated answers (e.g., `4,086,000`), so that I am not confused by formatting differences when verifying answer accuracy.

**Why this priority**: Preventing false-alarm confusion over harmless numeric formatting differences builds learner trust in both the source data and the evaluation results.

**Independent Test**: Inspect the tabular curriculum script comments and learner documentation to confirm plain-Korean explanations of raw-vs-formatted numeric representation are present and render cleanly.

**Acceptance Scenarios**:

1. **Given** a learner reading the tabular car-price RAG lesson, **When** they inspect the code comments and guidance notes, **Then** they find a clear plain-Korean note explaining why `4086000` in the table and `4,086,000` in the answer represent the same grounded fact.

---

### User Story 3 - Maintainable Cassette Refresh Workflow for Instructors (Priority: P3)

As a curriculum maintainer updating prompts or models over time, I want a documented, reproducible procedure for verifying and refreshing the offline recorded-response cassettes from live runs (with secrets scrubbed), so that offline evaluation fixtures stay aligned with real system behavior.

**Why this priority**: Recorded cassettes drift if prompts or model behaviors evolve; a clear refresh workflow keeps offline CI reliable without manual guesswork.

**Independent Test**: Follow the documented refresh guide and run both live and offline validation checks to confirm the cassette format remains valid, secret-free, and passing.

**Acceptance Scenarios**:

1. **Given** a maintainer who updated a RAG prompt or model configuration, **When** they follow the documented cassette maintenance guide, **Then** they can verify live groundedness, refresh recorded responses without leaking secrets, and pass offline validation checks.

---

### Edge Cases

- **Beginner Script Simplicity**: Adding self-evaluation or numeric formatting notes MUST NOT break or clutter the beginner step-by-step progression; core beginner scripts MUST remain concise and easy to read.
- **Offline Availability**: Learner self-evaluation demos MUST work deterministically offline using sample context/answers even when no external LLM API key is configured.
- **Secret Hygiene During Cassette Refresh**: Any documented refresh workflow MUST explicitly warn against committing API keys, tokens, or personal data into recorded fixtures.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The curriculum MUST provide an accessible, learner-facing self-evaluation capability as a collapsible (expander) panel inside an existing web RAG chatbot practice screen, evaluating retrieved context and generated answers across the three RAG Triad legs and presenting plain-Korean pass/fail diagnostics with curriculum upgrade hints.
- **FR-002**: The learner-facing self-evaluation capability MUST operate deterministically offline with sample curriculum inputs and MAY optionally evaluate live generated responses when a provider is available.
- **FR-003**: Tabular car-price curriculum materials MUST include beginner-friendly Korean explanations clarifying numeric formatting equivalence between raw table values (e.g., `4086000`) and comma-formatted LLM outputs (e.g., `4,086,000`), without altering the authentic data source.
- **FR-004**: Maintainer documentation MUST provide a clear, step-by-step Korean/English-compliant procedure and secret-scrubbing checklist for running live end-to-end verification and manually refreshing recorded-response cassettes using existing offline validation commands (documentation-focused, without adding a separate automated cassette-writing script).
- **FR-005**: All existing automated tests and strict syntax/compilation checks MUST continue to pass with zero regressions, and any new or updated Markdown documentation MUST render cleanly under GitHub Flavored Markdown rules.

### Key Entities

- **Self-Evaluation Check**: A learner-visible evaluation of `(query, context, answer, expected_facts)` returning a Triad pass/fail status, plain-Korean diagnosis, and recommended next curriculum stage.
- **Cassette Maintenance Procedure**: A documented workflow linking live end-to-end verification to sanitized offline recorded-response fixture updates.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Learners and instructors can run a self-evaluation check offline in under `5` seconds and receive plain-Korean Triad diagnostics for both passing and failing examples.
- **SC-002**: Tabular car-price lesson materials contain explicit, non-technical Korean guidance on raw-vs-comma numeric formatting equivalence with `0` regressions in script execution.
- **SC-003**: Maintainer documentation includes a complete cassette refresh checklist, and `100%` of repository automated checks (including Markdown GFM validation) pass with `0` failures.

## Assumptions

- Existing RAG Triad evaluation logic and recorded cassettes from Feature `013` are already present in the repository and serve as the foundation for this polish feature.
- Beginner scripts (`11`–`24`) intentionally stay minimal; any interactive or extended evaluation UI/script SHOULD be kept lightweight or optional so entry-level pacing is preserved.
