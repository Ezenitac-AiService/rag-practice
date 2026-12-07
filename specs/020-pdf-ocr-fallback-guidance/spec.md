# Feature Specification: Empty-Page PDF OCR Fallback and Vision LLM Guidance in Step 49

**Feature Branch**: `020-pdf-ocr-fallback-guidance`  
**Created**: 2026-12-07  
**Status**: Draft  
**Input**: User description: "그럼 49단계에, 비어있는 페이지(이미지로 되어있을것으로 예상되는 페이지)를 ocr로 폴백하는 부분에 주석으로만 명시하고, 아직 비전 llm 실습이 진행이 안되어있으니, 마찬가지로, 비어있는 페이지를 ocr 인식하는 부분에, 설명을 작성"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Automatic OCR Fallback for Empty PDF Pages (Priority: P1)

A learner using the Step 49 multi-format RAG chatbot uploads a scanned or image-only PDF (or a PDF mixing digital-text pages and scanned-image pages). When a page yields no selectable text, the ingestion pipeline automatically falls back to local OCR on that page so the document's visible text becomes searchable instead of failing as an empty file. Digital-text pages skip OCR and extract text directly as before.

**Why this priority**: Without empty-page OCR fallback, uploading `data/samples/sample_scanned.pdf` or any image-only PDF in Step 49 fails with an empty-content error even though learners just completed Step 48's file-based OCR lesson.

**Independent Test**: Can be fully tested by passing a real image-only PDF (and a mixed digital + image-only PDF) through the multi-format PDF parser and verifying that empty pages recover text via OCR while text-layer pages retain their direct text extraction without invoking OCR.

**Acceptance Scenarios**:

1. **Given** an image-only scanned PDF with no selectable text layer, **When** the learner uploads or parses it in Step 49's multi-format ingestion flow, **Then** each empty page automatically falls back to local OCR and produces searchable document chunks with page metadata.
2. **Given** a PDF containing both digital-text pages and an empty image-only page, **When** parsed, **Then** digital pages use direct text extraction and only the empty page triggers OCR fallback.

---

### User Story 2 - Pedagogical Comments & Vision LLM Forward Guidance (Priority: P2)

A learner inspecting the Step 49 code, UI guidance, or companion Korean study guide understands why empty PDF pages are treated as probable image pages and routed to OCR, and sees clear comment/documentation guidance noting that Vision LLM (covered later in Chapter 5, Step 53) is not implemented here yet and is the preferred future upgrade for Korean/multilingual scans or image-based tables and diagrams.

**Why this priority**: Clarifying the boundary between local OCR fallback and future Vision LLM processing prevents learner confusion when Korean scanned PDFs or complex tables do not parse perfectly in Step 49, without prematurely introducing Chapter 5 concepts into Chapter 4 code.

**Independent Test**: Can be fully tested by reviewing the Step 49 parser comments, chatbot stage guidance, and companion Korean guide to confirm the empty-page OCR fallback explanation and comment-only Vision LLM forward reference are present and Markdown checks pass.

**Acceptance Scenarios**:

1. **Given** the empty-page OCR fallback logic in the PDF parser, **When** a learner reads the code, **Then** Korean comments clearly explain the empty-page OCR fallback and note (without Vision LLM code) that Vision LLM is introduced later in Step 53 for Korean/multilingual or table/chart-heavy scans.
2. **Given** the Step 49 chatbot UI and companion Korean guide, **When** a learner reads the stage info and guide, **Then** they see how Step 48's OCR connects to Step 49's empty-page fallback and when to look ahead to Step 53's Vision LLM.

---

### Edge Cases

- What happens if an empty PDF page also yields no text after OCR (e.g., a blank white page or pure decorative graphic)? The parser skips empty results without crashing; if the entire PDF produces zero chunks across all pages, the existing empty-document Korean error guidance is returned.
- What happens if a PDF has multiple empty pages? The OCR engine should be initialized lazily (only when an empty page is encountered) and reused across pages of the document rather than reloading per page.
- What happens when uploading normal digital PDFs (`sample.pdf`, `전자정부웹사이트UIUX가이드라인.pdf`)? Digital pages with non-empty extracted text must not invoke OCR, preserving existing speed and output.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: During multi-format PDF parsing for Step 49, any PDF page whose direct plain-text extraction is empty after trimming whitespace MUST automatically fall back to local OCR on that rendered page.
- **FR-002**: PDF pages with non-empty direct plain-text extraction MUST NOT trigger OCR fallback, preserving existing digital PDF behavior and performance.
- **FR-003**: If a PDF page yields empty text from both direct extraction and OCR, the parser MUST skip that page gracefully without crashing, and if all pages yield empty content, return the existing clear Korean empty-document guidance.
- **FR-004**: The OCR engine MUST be initialized lazily (only when at least one empty PDF page is encountered) and reused across empty pages within the parse call.
- **FR-005**: The empty-page OCR fallback section MUST include beginner-friendly Korean comments explaining why empty pages are assumed to be image pages, how OCR fallback works, and explicitly noting **in comments only** (with no Vision LLM code) that Vision LLM is covered later in Step 53 for Korean/multilingual scans and image-based tables or diagrams.
- **FR-006**: Step 49's chatbot stage guidance and companion Korean guide MUST be updated to reflect empty-page OCR fallback (connecting Step 48) and the comment/guide-only Vision LLM forward note (connecting Step 53).
- **FR-007**: Automated tests MUST verify empty-page OCR fallback on real image-only and mixed PDFs without mocking the parser behavior, and all existing offline tests and Markdown GFM checks MUST continue to pass.

### Key Entities *(include if feature involves data)*

- **PDF Page Extraction Path**: Per-page routing between direct plain-text extraction (for digital pages) and lazy local OCR fallback (for empty/image-only pages).
- **Pedagogical Fallback Annotation**: Korean inline comments and Step 49 guide notes explaining OCR fallback and pointing ahead to Vision LLM (Step 53) without adding Vision LLM code.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Parsing a 2-page image-only scanned PDF (`data/samples/sample_scanned.pdf`) via the Step 49 multi-format parser succeeds with `0` errors and extracts searchable chunks from all pages (`2` pages).
- **SC-002**: Parsing a normal digital PDF triggers `0` OCR invocations while returning identical chunks as before.
- **SC-003**: 100% of offline automated tests (`tests/test_document_parsers.py`, `tests/test_lab_outputs.py`, `tests/test_markdown_gfm.py`, and full offline suite) pass after the update.

## Assumptions

- **No Vision LLM Code in Step 49**: Per user instruction, Vision LLM is referenced only in Korean comments and Step 49 documentation (`docs/49_다중포맷_카테고리_RAG_챗봇.md`), because Vision LLM is first taught in Chapter 5 (`53_vision_base.py`).
- **Offline Local OCR**: Empty-page OCR fallback uses the same local CPU OCR capability already installed and taught in Steps 25 and 48, requiring no API keys or network access.
