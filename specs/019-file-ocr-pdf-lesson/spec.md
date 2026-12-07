# Feature Specification: File-Based Scanned PDF OCR Lesson

**Feature Branch**: `019-file-ocr-pdf-lesson`  
**Created**: 2026-12-07  
**Status**: Draft  
**Input**: User description: "25_ocr_pdf_base.py 에서 ocr 실습을 했잖아? 그럼 47_pdf_parser_base.py 과 48단계 사이에 ocr을 이용한 실습단계도 있어야지? 27단계에서는 이미지로 된 pdf를 메모리에만 올렸었는데, 새로 만드는 실습 단계에서는 파일에서 읽어오게 하면 더 좋을거 같아"

## Clarifications

### Session 2026-12-07

- Q: Should the new scanned PDF OCR lesson be a standalone CLI parser base lesson only, or also integrate OCR fallback into the multi-format RAG chatbot? → A: Standalone CLI lesson only; the multi-format RAG chatbot is updated only for step numbering and stage guidance.
- Q: Should the new OCR lesson take Step 48 and shift the existing multi-format RAG chatbot to Step 49? → A: Yes; assign Step 48 to the new file-based OCR lesson and renumber the multi-format RAG chatbot to Step 49.
- Q: What kind of scanned PDF sample file should be stored on disk for Step 48? → A: A 1-2 page scanned PDF in `data/samples/` containing multi-line English/alphanumeric text.
- Q: Where should the explanation of local OCR multilingual limitations and Vision LLM alternative guidance for image-based PDFs be included? → A: Include both in the Step 48 script (Korean comments and CLI summary note) and in its companion Korean guide (`docs/`), referencing Step 53 without adding extra lab steps.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Run Standalone File-Based OCR Lesson (Priority: P1)

A learner progressing through Chapter 4's document-parser sequence finishes Step 47 (standard text-based PDF extraction) and runs the new intermediate OCR lesson before moving on to the multi-format RAG chatbot. Instead of generating an image-only PDF in memory as in the earlier Step 25 exercise, the learner runs a standalone lesson that reads a real scanned/image-only PDF file from disk, observes that standard text extraction returns no text, and sees optical character recognition recover the text from the file.

**Why this priority**: This directly fills the missing pedagogical bridge between standard PDF text extraction (Step 47) and integrated multi-format RAG ingestion, while upgrading the OCR exercise from an in-memory simulation to a realistic file-reading workflow.

**Independent Test**: Can be fully tested by executing the new lesson script directly against the sample scanned PDF file on disk and verifying that it prints the curriculum progression banner, reports zero extracted plain text, and outputs the OCR-recognized text lines without requiring external network calls or an interactive web UI.

**Acceptance Scenarios**:

1. **Given** a scanned image-only PDF sample file exists on disk, **When** the learner runs the new Step 48 lesson, **Then** the lesson reads the file from disk, demonstrates that standard text extraction yields empty text, runs OCR on the rendered page, and prints the recognized text lines clearly in Korean.
2. **Given** the learner checks the lesson's stage banner, **When** the lesson runs, **Then** it clearly links the previous step (Step 47: standard PDF text extraction), the current step (Step 48: file-based scanned PDF OCR), and the next step (Step 49: multi-format RAG chatbot).

---

### User Story 2 - Seamless Curriculum Numbering & Documentation Sync (Priority: P2)

A learner or instructor browsing the repository, reading the Korean study guides, or running the multi-format RAG chatbot sees a continuous, contradiction-free progression from Step 47 through the new OCR step (Step 48) to the multi-format RAG chatbot (renumbered to Step 49).

**Why this priority**: Inserting a lesson between Step 47 and the former Step 48 requires consistent numbering across script filenames, stage banners, companion guides, and automated lesson checks so learners are never confused by mismatched step numbers.

**Independent Test**: Can be fully tested by checking that all step banners, companion documentation files, curriculum indices, and automated verification checks reference Step 47 → Step 48 → Step 49 consistently and pass all offline checks.

**Acceptance Scenarios**:

1. **Given** the new Step 48 lesson is inserted after Step 47, **When** the learner views the repository index, companion guides, or the multi-format RAG chatbot's stage info, **Then** the multi-format RAG chatbot is consistently presented as Step 49 following Step 48.
2. **Given** the offline verification suite runs after the curriculum update, **When** lesson outputs and documentation formatting are checked, **Then** every check passes with no broken references or formatting errors.

---

### Edge Cases

- What happens if the sample scanned PDF file on disk is missing or unreadable when the learner runs the lesson? The lesson should report a clear, learner-friendly Korean error message identifying the missing file path rather than failing with an obscure stack trace.
- What happens if a scanned PDF page contains no recognizable text? The lesson should handle empty OCR results gracefully and report `0` recognized lines without crashing.
- What happens if the learner runs the lesson in an offline environment (no external LLM/API keys configured)? The lesson must complete locally using only local file reading and local OCR.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The curriculum MUST include a new standalone CLI lesson positioned between Step 47 (standard PDF text extraction) and the multi-format RAG chatbot, numbered as **Step 48**.
- **FR-002**: The new Step 48 lesson MUST read an image-only (scanned) PDF sample file directly from disk rather than constructing an in-memory-only PDF.
- **FR-003**: The repository MUST include a deterministic, offline-accessible 1-2 page sample image-only PDF file in `data/samples/` containing multi-line English/alphanumeric text so learners can run Step 48 immediately without manual setup or external language packs.
- **FR-004**: The new Step 48 lesson MUST demonstrate both why standard text extraction fails on image-only PDFs (returning empty text) and how OCR extracts the embedded visual text from the file.
- **FR-005**: If the target sample PDF file is missing or cannot be opened, the new Step 48 lesson MUST display a clear Korean guidance message instead of an unhandled crash.
- **FR-006**: The existing multi-format RAG chatbot (formerly Step 48) MUST be renumbered to **Step 49**, and all stage banners, cross-references, companion Korean guides, and automated tests MUST be updated to reflect the Step 47 → Step 48 → Step 49 progression without modifying the chatbot's document ingestion pipeline.
- **FR-007**: All new and updated lesson files, companion guides, and automated tests MUST adhere to the repository's existing formatting, readability, and offline-testability standards.
- **FR-008**: Both the Step 48 script (via Korean comments and a concise CLI summary note) and its companion Korean guide MUST explain the multilingual limitations of the default local OCR engine and guide learners toward using a Vision LLM (referencing Step 53) for Korean/multilingual or complex image-based PDFs, without adding extra lab steps.

### Key Entities *(include if feature involves data)*

- **Sample Scanned PDF File**: A persistent 1-2 page image-only PDF file stored in `data/samples/`, containing multi-line rendered English/alphanumeric text without a selectable text layer.
- **Step 48 OCR Lesson**: A standalone curriculum script and companion Korean guide teaching file-based OCR extraction for scanned PDFs.
- **Step 49 Multi-Format Chatbot**: The renumbered multi-format RAG chatbot lesson that succeeds Step 48 in Chapter 4.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Running the new Step 48 lesson against the included sample scanned PDF file completes in a single command offline, reports `0` characters from plain text extraction, and extracts 100% of the sample text lines via OCR.
- **SC-002**: 100% of Chapter 4 stage references across lesson scripts, companion Korean guides, and repository indices reflect the sequential order `41` through `49` without numbering gaps or conflicts.
- **SC-003**: 100% of the offline automated verification suite passes after adding Step 48 and renumbering Step 49.

## Assumptions

- **Numbering Convention**: Confirmed that Chapter 4 uses sequential two-digit step numbers `41`–`49`, assigning `48` to the new file-based OCR lesson and shifting the existing multi-format RAG chatbot from `48` to `49` without touching Chapters 5 (`51`–`54`) or 6 (`61`–`64`).
- **Scope**: Step 48 focuses on standalone file-based OCR extraction (paralleling Steps 43–47). Adding OCR fallback directly inside the Step 49 chatbot's multi-format ingestion pipeline is out of scope unless separately requested.
- **User Reference Clarification**: The user's mention of "27단계" refers to the existing in-memory OCR lesson (`25_ocr_pdf_base.py`), as no step `27` exists in the curriculum.
