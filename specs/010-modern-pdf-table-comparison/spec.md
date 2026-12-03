# Feature Specification: Step 23 Table-Page & Metadata Comparison Output

**Feature Branch**: `010-modern-pdf-table-comparison`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: User description: "23단계 출력을 보면, 메타데이터가 안찍히고 비교하기 힘듬 테이블이 있는 페이지를 비교하는게 좋을거 같음 + 훈련생 Win10 PC에서 RapidOCR 설치 경고 및 langchain-community DeprecationWarning이 뜨지 않도록 개선"

## Clarifications

### Session 2026-12-03

- Q: `langchain-community` `DeprecationWarning` 및 불필요한 경고 제거를 이번 작업(`010`)에서 `23_modern_pdf_rag.py`에만 적용할까요, 아니면 `22_pdf_rag.py` 등 다른 실습 파일까지 함께 적용할까요? (FR-009) → A: `23_modern_pdf_rag.py`(및 필요한 공용 헬퍼·테스트)만 대상으로 한다.
- Q: 테이블이 포함된 페이지를 22단계(일반 텍스트) vs 23단계(마크다운)로 비교 출력할 때, 각 방식의 본문 미리보기 분량은 어느 정도로 제한할까요? (FR-004) → A: 각 방식당 표 영역 중심 최대 10줄(약 400자) 이내로 발췌하고 초과 시 `...` 생략 표시를 붙인다.
- Q: 23단계 스크립트 출력이 개선될 때, 교안 문서(`docs/23_현대적_마크다운_PDF_RAG.md`)의 예상 출력·비교 안내도 함께 동기화할까요? → A: `docs/23_현대적_마크다운_PDF_RAG.md`의 실습 확인 안내도 새 테이블 페이지·메타데이터 비교 출력에 맞춰 함께 보완한다.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Meaningful Header Metadata Visibility (Priority: P1)

As a non-CS-major vocational trainee running the Lesson 23 lab, I want the console output to display a chunk that actually contains extracted section header metadata (rather than an empty `{}` dictionary from an unheaded cover/intro chunk) so that I can immediately verify that structure-aware chunking captures document hierarchy.

**Why this priority**: Showing `샘플 메타데이터: {}` directly contradicts the lesson's core learning claim ("heading hierarchy metadata is preserved") and confuses beginners into thinking metadata extraction failed.

**Independent Test**: Run the Lesson 23 comparison output and verify that the displayed structure-aware chunk sample includes non-empty heading metadata (e.g., `h1`, `h2`, or `h3`) whenever the source document contains headings.

**Acceptance Scenarios**:

1. **Given** the target PDF contains headings that produce chunks with heading metadata, **When** the Lesson 23 comparison summary is displayed, **Then** the sample metadata shown for the structure-aware chunk is non-empty and displays the captured heading hierarchy.
2. **Given** a document has leading unheaded pages (such as a cover page) whose first chunk has empty metadata, **When** selecting the representative sample chunk, **Then** the system skips empty-metadata leading chunks and selects a chunk with populated heading metadata.

---

### User Story 2 - Side-by-Side Table-Page Comparison (Priority: P2)

As a trainee comparing Lesson 22 (plain-text extraction) and Lesson 23 (structure-aware Markdown extraction), I want to see a side-by-side excerpt and metadata comparison from a PDF page that contains a table so that I can clearly see how plain-text extraction flattens table structure whereas Markdown extraction preserves table rows, columns, and section context.

**Why this priority**: Chunk counts alone (`44개` vs `23개`) do not show *why* Lesson 23 improves RAG quality; seeing a real table page extracted both ways makes the structural advantage concrete for beginners.

**Independent Test**: Inspect the Lesson 23 comparison output on `전자정부웹사이트UIUX가이드라인.pdf` and verify that it identifies a table-containing page/section and prints bounded, readable excerpts plus metadata from both the plain-text baseline and the Markdown structure-aware output.

**Acceptance Scenarios**:

1. **Given** the PDF contains at least one page with a table, **When** the Lesson 23 comparison step runs, **Then** it locates a representative table-containing page/section and displays:
   - The plain-text baseline chunk/page excerpt and its page/source metadata.
   - The Markdown structure-aware chunk excerpt (preserving Markdown table structure) and its heading metadata.
2. **Given** the terminal output is viewed during a classroom demonstration or self-study, **When** comparing the two excerpts, **Then** each excerpt is bounded to a concise, readable preview length so the comparison fits cleanly on screen without flooding the terminal before the RAG Q&A output.

---

### User Story 3 - Clean Learner Console & Graceful Fallback (Priority: P3)

As an instructor or non-CS-major trainee running the script on Windows 10 or Ubuntu, I want the console output to be free of confusing optional-OCR installation warnings (`RapidOCR is missing`) and noisy deprecation banners, while handling PDFs without tables or headings gracefully without crashing.

**Why this priority**: Optional OCR warnings mislead Windows 10 trainees into thinking their environment setup failed or requires installing extra OCR packages, and deprecation banners obscure the actual lesson comparison output.

**Independent Test**: Run Lesson 23 and automated tests on both a table-containing PDF and a document without tables/headings, confirming zero `RapidOCR is missing` or deprecation warning messages and zero test failures.

**Acceptance Scenarios**:

1. **Given** a trainee runs Lesson 23 on a text-based PDF without RapidOCR installed (e.g., Windows 10 lab PC), **When** Markdown extraction runs, **Then** no `RapidOCR is missing` warning banner is printed to the terminal.
2. **Given** the Lesson 23 baseline comparison loads the PDF, **When** the script runs, **Then** no noisy `langchain-community` deprecation warning is emitted to the terminal.
3. **Given** a PDF has no detectable tables, **When** the comparison runs, **Then** it falls back cleanly to comparing a representative body/heading chunk without raising an error and prints a clear Korean note.
4. **Given** the updated Lesson 23 script and helper/test suite, **When** the Lesson 23 script runs end-to-end and the repository test suite runs, **Then** the RAG Q&A output and all automated tests continue to pass without regressions.

---

### Edge Cases

- **Cover / Leading Unheaded Pages**: A PDF's first page often lacks Markdown headings, resulting in `{}` metadata on chunk `0`. Sample selection MUST inspect subsequent chunks to find populated heading metadata.
- **Page Mapping Between Plain Text and Markdown**: Whole-document Markdown extraction may not carry per-page `page` numbers in `MarkdownHeaderTextSplitter` metadata unless matched or extracted per page; locating a table-containing page explicitly ensures both baseline and Markdown previews show the **same** table page for a fair apples-to-apples comparison.
- **Large Tables Flooding Terminal Output**: Full tables can span dozens of lines. Preview excerpts MUST be capped cleanly (e.g., concise line/character limit) with a clear truncation indicator so later Q&A output remains easy to read.
- **Document Without Tables or Headings**: If a tested document contains neither Markdown tables nor headings, the comparison MUST still report chunk counts and a safe fallback preview without throwing `IndexError` or `StopIteration`.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The Lesson 23 comparison output MUST display a non-empty heading metadata sample (such as `h1`, `h2`, `h3`) for the structure-aware chunks whenever at least one chunk contains heading metadata, rather than blindly printing chunk `0`'s `{}` metadata.
- **FR-002**: The Lesson 23 comparison MUST automatically identify a representative PDF page that contains a table and extract/display corresponding excerpts from both the Lesson 22 plain-text approach and the Lesson 23 Markdown structure-aware approach for that same page.
- **FR-003**: For the selected table page, the console output MUST display both approaches' metadata and bounded content previews side by side (sequentially labeled blocks for Lesson 22 vs Lesson 23) so learners can visually contrast flattened plain text against preserved Markdown table syntax.
- **FR-004**: Excerpt previews MUST be bounded to at most 10 lines (and approximately 400 characters) centered around the table region per approach, appending a clear truncation indicator (`...`) when exceeded so terminal output remains concise and readable.
- **FR-005**: If no table-containing page or no heading metadata is found in a document, the comparison MUST fall back gracefully with a clear Korean message without crashing.
- **FR-006**: Existing Lesson 23 vector store indexing, RAG Q&A queries, and out-of-scope refusal behavior MUST remain intact.
- **FR-007**: Automated tests MUST verify the non-empty metadata selection, table-page detection/comparison helper behavior, and no-table fallback case using real local inputs.
- **FR-008**: Text-based PDF Markdown extraction in Lesson 23 MUST suppress/avoid optional OCR missing warnings (e.g., `Warning: RapidOCR is missing`) so trainees are not misled into installing extra OCR tools.
- **FR-009**: Lesson 23 (`23_modern_pdf_rag.py`) MUST avoid emitting noisy third-party deprecation warnings (such as `langchain-community` sunset warnings) during baseline PDF loading; other lessons such as Lesson 22 remain out of scope for this feature.
- **FR-010**: The Lesson 23 instructional guide (`docs/23_현대적_마크다운_PDF_RAG.md`) MUST be updated to align its practice verification notes with the improved table-page and heading-metadata comparison output while preserving its existing introduction Mermaid diagram and GFM/CommonMark compliance.

### Key Entities

- **Comparison Sample Pair**: A paired representation of the same target PDF page/section showing (a) the plain-text extraction excerpt and metadata and (b) the Markdown structure-aware excerpt and heading metadata.
- **Table Page Candidate**: A page within the source PDF identified as containing tabular structure, used to anchor an apples-to-apples comparison between Lesson 22 and Lesson 23.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Running Lesson 23 on `전자정부웹사이트UIUX가이드라인.pdf` displays non-empty heading metadata (`h1`/`h2`/`h3` keys present) instead of `{}` in 100% of runs.
- **SC-002**: Running Lesson 23 displays a side-by-side comparison of the same table-containing PDF page, where the Lesson 23 preview visibly preserves Markdown table pipe/row structure while Lesson 22 shows plain-text extraction.
- **SC-003**: Each comparison excerpt is bounded within 10 lines (~400 characters), fitting comfortably in a single terminal screen alongside the summary without obscuring the subsequent RAG Q&A output.
- **SC-004**: 100% of existing and newly added automated tests pass with zero failures or skipped assertions.
- **SC-005**: Running Lesson 23 produces clean terminal output with `0` `RapidOCR is missing` warnings and `0` `langchain-community` deprecation warnings on both Linux and Windows 10 environments.

## Assumptions

- `전자정부웹사이트UIUX가이드라인.pdf` contains multiple pages with tables and headings, so dynamic detection will reliably find a table page without hardcoding a fragile page number.
- The Lesson 23 comparison is primarily a terminal-based pedagogical demonstration; keeping the preview concise (roughly 8–12 lines or ~300–500 characters per excerpt) balances clarity and readability on classroom projectors.
- The Lesson 23 guide in `docs/23_현대적_마크다운_PDF_RAG.md` will be updated to reflect the new table-page and heading-metadata comparison output while keeping its newly added Mermaid introduction diagram and existing `## 개념 설명` ASCII diagram intact.
