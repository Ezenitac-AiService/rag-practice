# Feature Specification: Step 23 Pedagogical Code Comments Enhancement

**Feature Branch**: `011-step23-pedagogical-comments`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: User description: "방금 작업한 23 단계의 수정 내용에 주석이 좀 부실해 + 23단계에서 추가한 rag_util.py의 메소드들 주석도 부실해"

## Clarifications

### Session 2026-12-03

- Q: 23단계에서 추가한 `rag_helpers/rag_utils.py`의 메서드들 주석도 보강해야 하나요? → A: 예. `select_sample_metadata_chunk`, `find_first_table_page_index`, `format_comparison_excerpt` 세 메서드의 매개변수, 반환 형태(예: `(인덱스, 청크)` 튜플, `None`), 조건 분기(`|` 빠른 사전 검사, `prefer_table` 표 시작 탐색), 슬라이싱·절단 경계(`max_lines`, `max_chars`, `...`)를 비전공자 눈높이의 한국어 주석으로 상세히 보강한다.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Beginner-Friendly Korean Comments in Step 23 Lab Script (Priority: P1)

As a non-CS-major vocational trainee reading the Lesson 23 lab script, I want clear, plain-Korean inline comments explaining *why* each recently added step exists and *what* each technical option or fallback does, so that I can follow the code without guessing unfamiliar library options or Python patterns.

**Why this priority**: The main Lesson 23 script is the primary file trainees read and run during class; unexplained parameters, list comprehensions, and fallback branches create immediate comprehension barriers for non-CS beginners.

**Independent Test**: Read every newly added or modified block in the Lesson 23 script from top to bottom and verify that every non-trivial step, option, and technical term has a plain-Korean explanation accessible to a high-school-level beginner.

**Acceptance Scenarios**:

1. **Given** a trainee inspects the PDF extraction and baseline loading section of Lesson 23, **When** they read the code, **Then** plain-Korean comments explain why OCR probing is disabled for text PDFs, what per-page chunk extraction produces, and why direct page extraction replaces deprecated third-party loaders.
2. **Given** a trainee inspects the comparison and fallback output section of Lesson 23, **When** they read the code, **Then** plain-Korean comments explain why empty-metadata cover chunks are skipped, how a table-containing page is chosen (including the 0-based index vs 1-based page number difference), and why excerpts are capped for terminal readability.

---

### User Story 2 - Clear Korean Explanations in Shared Comparison Helpers (Priority: P2)

As a learner or instructor reviewing the shared utility helpers added for Lesson 23, I want each helper function's logic—especially pattern matching, boundary checks, and table-centering truncation—to have step-by-step Korean comments explaining unavoidable terms in plain language.

**Why this priority**: Trainees are encouraged in Lesson 23's practice exercises to inspect the shared helper module; concise helper logic without beginner comments (such as regex symbols, tuple returns, or slice bounds) looks opaque to entry-level learners.

**Independent Test**: Inspect all newly added helper functions and module-level constants in the shared helper module and verify that every non-obvious condition, regex/pattern rule, and truncation boundary is documented in plain Korean.

**Acceptance Scenarios**:

1. **Given** a trainee opens the shared helper module to study how metadata selection, table-page detection, and bounded excerpt formatting work, **When** they read each helper function, **Then** inline Korean comments explain why empty metadata is skipped, how Markdown table separators are distinguished from plain text, and how line/character limits prevent terminal overflow.

---

### User Story 3 - Comment Clarity in New Unit Tests & Zero Behavior Regression (Priority: P3)

As a course maintainer, I want the newly added unit tests to clearly explain in Korean *what scenario* each test verifies and *why* it matters, while ensuring all code formatting, behavior, and automated tests remain 100% intact.

**Why this priority**: Comment-only pedagogical improvements must preserve exact runtime behavior and test coverage without introducing syntax, lint, or regression issues.

**Independent Test**: Inspect the newly added test cases for Korean explanatory comments and run the full repository test suite and compile check to verify zero behavior changes or failures.

**Acceptance Scenarios**:

1. **Given** the updated Lesson 23 script, shared helper module, and test cases, **When** the repository compile check and full automated test suite run, **Then** all checks pass with zero warnings, errors, or skipped assertions.

---

### Edge Cases

- **Unavoidable Technical Terms**: Terms like `0-based index` vs `1-based page number`, `tuple`, `OCR`, `DeprecationWarning`, `regex`, and `slicing` MUST be explained in plain Korean inline rather than assumed known.
- **Line Width & Readability**: Comments MUST remain clean and readable without cluttering every trivial variable assignment or breaking existing docstrings and behavior.
- **Preserving Existing Comments**: Existing pedagogical comments unrelated to the recent Lesson 23 changes MUST be preserved intact.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: All recently added or modified sections in the Lesson 23 script (`23_modern_pdf_rag.py`) MUST include clear, beginner-friendly Korean inline comments explaining *why* each step exists, *what* key parameters do, and any unavoidable technical terms (such as OCR disabling, per-page extraction, 0-based vs 1-based page numbering, metadata fallback, and excerpt bounds).
- **FR-002**: All recently added helper functions in the shared RAG utility module (`rag_helpers/rag_utils.py`)—specifically `select_sample_metadata_chunk` (empty-list guard, `enumerate`, `(index, Document)` tuple return, fallback reason), `find_first_table_page_index` (fast `"|"` pre-check, regex table-separator matching, `0-based` index vs `None` return), and `format_comparison_excerpt` (blank-line filtering, `prefer_table` table-start scan, list slicing bounds `max_lines`/`max_chars`, and `"..."` truncation)—MUST include detailed plain-Korean inline comments explaining their parameters, conditional logic, return values, and boundary handling.
- **FR-003**: Newly added unit tests for the Lesson 23 comparison helpers (`tests/test_rag_utils.py`) MUST include concise Korean comments explaining the pedagogical/functional purpose of each test case.
- **FR-004**: Adding comments MUST NOT alter runtime logic, public function signatures, console output formatting, or existing unrelated comments and docstrings.
- **FR-005**: All modified Python files MUST pass strict warning-as-error bytecode compilation and the full automated test suite with zero failures.

### Key Entities

- **Annotated Lesson Block**: A newly added or modified code section in `23_modern_pdf_rag.py`, `rag_helpers/rag_utils.py`, or `tests/test_rag_utils.py` paired with plain-Korean beginner explanations.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of newly added/modified logical blocks across `23_modern_pdf_rag.py`, `rag_helpers/rag_utils.py`, and `tests/test_rag_utils.py` contain plain-Korean inline explanations accessible to non-CS beginners.
- **SC-002**: Zero runtime behavior changes occur in Lesson 23 output or helper return values.
- **SC-003**: 100% of existing repository compile checks and automated tests pass after comment updates.

## Assumptions

- Only comment/explanation additions are requested; no functional refactoring, output format change, or Markdown documentation edits are needed unless an inconsistency is discovered.
- The `_MARKDOWN_TABLE_SEP_RE` comment already added in `rag_helpers/rag_utils.py` serves as the baseline style, and the remaining new functions and `23_modern_pdf_rag.py` / `tests/test_rag_utils.py` blocks should be brought up to the same pedagogical clarity standard.
