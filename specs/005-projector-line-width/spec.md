# Feature Specification: Projector-Friendly 70-Column Line Width Formatting

**Feature Branch**: `005-projector-line-width`  
**Created**: 2026-12-02  
**Status**: Clarified  
**Input**: User description: "교안 문서들의 좌우 폭 보정하는 스펙 작성 — 프로젝터에 띄우는 교안 코드의 글자 크기 및 훈련생들의 시인성을 위해 한 줄에 영문 기준 70글자 폭으로 문서를 정리"

## Clarifications

### Session 2026-12-02

- Q: Should the 70-column formatting include Python lesson scripts (`11`–`64`) in addition to Markdown docs (`docs/*.md`, `README.md`)? → A: Yes—include all 24 lesson scripts (`[1-6][0-9]_*.py`), all 25 `docs/*.md` files, and `README.md` (50 files total).
- Q: How should wide Markdown tables and unbreakable tokens/URLs be handled at 70 display columns? → A: Keep compact tables that fit within 70 display columns, convert wide multi-column tables (such as wide roadmaps or long symptom/fix tables) into structured <=70-column lists/blocks, wrap long shell commands with `\`, and allow narrow exemptions only for unbreakable single URLs or long relative Markdown link targets.

## Background & Current Measurement

When projecting lesson materials onto a classroom screen with large fonts for trainee readability, horizontal scrolling or erratic soft-wrapping obscures structure. An initial width measurement across the repository (counting East Asian wide characters as 2 display columns and ASCII/narrow characters as 1 display column) shows:

- `docs/*.md` (25 files): 288 lines exceed 70 display columns (up to 278 columns).
- `README.md` (1 file): 44 lines exceed 70 display columns (up to 270 columns).
- `[1-6][0-9]_*.py` (24 lesson files): 566 lines exceed 70 display columns (up to 237 columns).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Projector-Readable Markdown Teaching Guides (`docs/` & `README.md`) (Priority: P1)

As an instructor projecting teaching guides on a classroom screen, I want every prose line, heading, code block, diagram, and table/list in `docs/*.md` and `README.md` to fit within 70 display columns so trainees in the back row can read enlarged text without horizontal scrolling or broken line wraps.

**Why this priority**: Teaching guides (`docs/*.md`) and `README.md` are the primary visual materials displayed on the projector during live lectures.

**Independent Test**: Running an automated display-width checker across `docs/*.md` and `README.md` reports zero non-exempt lines exceeding 70 display columns, and all relative links and 8-section guide checks continue to pass.

**Acceptance Scenarios**:

1. **Given** any prose paragraph, bullet list, code block, or ASCII diagram in `docs/*.md` and `README.md`, **When** measured by East Asian display width (wide = 2 columns, narrow = 1 column), **Then** every line fits within 70 display columns.
2. **Given** wide Markdown tables in `docs/*.md` and `README.md`, **When** reformatted for 70-column projection, **Then** compact tables fit within 70 columns and wide tables are converted into clean <=70-column structured lists/blocks.
3. **Given** all existing Markdown links and 8-section guide requirements, **When** reformatting is complete, **Then** 100% of links, commands, and content remain accurate and intact.

---

### User Story 2 - Projector-Readable Lesson Scripts (`11`–`64`) (Priority: P2)

As an instructor projecting Python lesson code in an IDE/editor at large font size, I want comments, banners, and long string literals in all 24 lesson scripts (`11`–`64`) to wrap cleanly within 70 display columns so trainees can read the full logic without horizontal scrolling.

**Why this priority**: Lesson scripts are shown live on the projector alongside teaching guides.

**Independent Test**: Running the display-width checker on `[1-6][0-9]_*.py` reports zero non-exempt lines exceeding 70 display columns, and `py_compile` + `pytest` pass with identical runtime behavior.

**Acceptance Scenarios**:

1. **Given** long Korean comments, docstrings, or string literals in `[1-6][0-9]_*.py`, **When** wrapped to <= 70 display columns (using multi-line comments or implicit string literal concatenation in parentheses), **Then** all 24 scripts compile cleanly and preserve identical runtime behavior.

---

### Edge Cases

- What happens when a single unbreakable token (e.g., an `https://...` URL, a long Markdown link `[label](docs/...)`, or a long `uv add` command) exceeds 70 display columns? Long shell commands are wrapped with `\`, Markdown links use concise labels or reference-style links `[label][id]` where helpful, and single unbreakable URLs/long relative link targets are explicitly exempted in the width checker.
- What happens to Korean + English mixed lines? Width MUST be calculated in **display columns** (full-width Hangul/CJK = 2 columns, half-width ASCII = 1 column), matching monospace editor/terminal rendering on a projector.
- What happens to Python runtime string output when wrapping strings in `.py` files? Wrapped Python UI/print strings MUST preserve exact intended wording and newlines (using adjacent string literals inside parentheses without unintended extra spaces/newlines).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Display width MUST be measured using terminal/monospace column rules (East Asian Wide/Fullwidth characters = 2 columns, ASCII/Narrow characters = 1 column), targeting a maximum of **70 display columns** per line.
- **FR-002**: All 25 `docs/*.md` files and `README.md` MUST be wrapped and formatted so prose, headings, lists, code blocks, ASCII diagrams, and compact tables fit within 70 display columns, converting wide tables into <=70-column structured lists/blocks.
- **FR-003**: All 24 lesson scripts (`[1-6][0-9]_*.py`) MUST wrap comments, docstrings, banners, and long string/expression lines to <=70 display columns without altering runtime behavior or breaking Python syntax.
- **FR-004**: An automated width-verification script MUST validate the 70-column constraint across all 50 in-scope files (`README.md`, 25 `docs/*.md`, 24 `[1-6][0-9]_*.py`), with narrow, explicit exemptions only for single unbreakable URLs or unbreakable relative Markdown link definitions.
- **FR-005**: All existing verification gates (relative link integrity, 24-guide 8-section check, `.py` filename reference check, `py_compile` on all 24 scripts, and `pytest`) MUST continue to pass after reformatting.

### Key Entities

- **Display Column Width**: The rendered horizontal width of a line in a monospace editor/terminal (`sum(2 if EastAsianWidth in ('W', 'F') else 1)`), capped at `70`.
- **Width Exemption Rule**: Narrow exemption for lines whose excess width is caused solely by a single unbreakable URL or relative Markdown link target.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of non-exempt lines across all 50 in-scope files (`README.md`, 25 `docs/*.md`, 24 `[1-6][0-9]_*.py`) measure `<= 70` display columns.
- **SC-002**: Zero broken Markdown links, zero missing guide sections, zero bad `.py` references, and zero syntax or test regressions occur after reformatting (`45/45` tests pass).
- **SC-003**: Automated width verification runs in under 2 seconds as a repeatable check.

## Assumptions

- Trainees and instructors view code and Markdown in monospace fonts where Hangul characters occupy 2 ASCII character widths.
- Historical specification records under `specs/`, archived files under `backup/`, `rag_helpers/`, and `tests/` are out of scope and left unchanged.
