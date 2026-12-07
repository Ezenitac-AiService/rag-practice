# Feature Specification: Step 25 Scanned PDF Generation & OCR Verification Enhancements

**Feature Branch**: `021-step25-ocr-improvements`  
**Created**: 2026-12-07  
**Status**: Draft  
**Input**: User description: "/home/silverwoods/DEV/CODE/python/27_RAG/25_ocr_pdf_base.py 파일의 변경점을 검토, 검증, 평가, 분석해서 변경점을 교안에 반영할지 타당성 검토하고, 반영해야 한다는 결론이 나오면 스펙 작성"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Generate, Persist, and Verify Simulated Scanned PDF in Step 25 (Priority: P1)

A learner running Step 25 sees how a simulated image-only PDF is safely created with standard page dimensions and lossless compression, saved to a dedicated ignored output folder (`outputs/`) rather than polluting the repository root, and verified from disk for embedded image objects, empty plain-text layer, OCR confidence scores, and exact-match comparison against the source text.

**Why this priority**: Adopting the improved Step 25 checks teaches learners how to verify that a PDF truly contains raster images rather than selectable text and how to inspect OCR confidence and accuracy, while moving the generated file into `outputs/` prevents untracked artifact clutter in Git.

**Independent Test**: Can be fully tested by executing `25_ocr_pdf_base.py` offline and verifying it saves the generated PDF under `outputs/`, confirms `0` plain-text characters, prints OCR recognized text, confidence score, and exact-match status, and leaves the Git working tree clean of untracked root PDFs.

**Acceptance Scenarios**:

1. **Given** the learner runs Step 25, **When** the script generates the simulated scanned PDF and writes it to `outputs/`, **Then** the file is created cleanly inside `outputs/` without creating untracked files in the repository root.
2. **Given** the generated scanned PDF is reopened from disk, **When** Step 25 inspects and OCR-parses it, **Then** it verifies embedded image presence, `0`-character plain text, OCR confidence score, and exact-match comparison with the original sample string.

---

### User Story 2 - Synchronize Step 25 Korean Guide & Automated Checks (Priority: P2)

A learner reading Step 25's companion Korean guide sees the updated workflow (saving to `outputs/`, verifying image-only structure, inspecting OCR confidence score and exact match), and automated tests verify the updated outputs cleanly.

**Why this priority**: Keeping the companion guide and automated test assertions aligned with the updated Step 25 script prevents documentation drift and ensures regressions are caught.

**Independent Test**: Can be fully tested by running the Step 25 automated output test and Markdown GFM checks offline and confirming all pass.

**Acceptance Scenarios**:

1. **Given** Step 25 includes disk-output verification, confidence scores, and exact-match reporting, **When** a learner reads Step 25's companion Korean guide, **Then** the guide accurately describes those steps and expected outputs.
2. **Given** the offline verification suite runs, **When** Step 25 output checks and Markdown GFM checks execute, **Then** all assertions pass without leaving untracked files in the repository root.

---

### Edge Cases

- What happens if the `outputs/` directory does not exist when a learner runs Step 25 on a fresh clone? Step 25 must create the `outputs/` parent directory automatically before writing the generated PDF.
- What happens if OCR output differs slightly from the source string (e.g., punctuation or spacing)? Step 25 reports `False` for exact match and prints both expected and recognized strings for inspection rather than crashing.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Step 25 MUST adopt the context-managed, dimension-preserving, compressed scanned-PDF generation and structural verification checks (embedded image presence, `0`-character plain-text check, OCR confidence score, and normalized exact-match reporting).
- **FR-002**: Step 25 MUST write its generated scanned PDF to `outputs/scanned_sample.pdf` (creating `outputs/` if missing) rather than the repository root, so running the lesson or test suite does not leave untracked files in Git.
- **FR-003**: Any pre-existing untracked `scanned_sample.pdf` at the repository root MUST be removed so the working tree stays clean.
- **FR-004**: Step 25's companion Korean guide MUST be updated to reflect saving to `outputs/`, verifying image-only structure, and checking OCR confidence scores and exact-match results.
- **FR-005**: Automated verification for Step 25 MUST assert the updated output signals (saved path in `outputs/`, `0` plain-text characters, OCR text, confidence score, and exact-match line) and pass all offline tests and GFM checks.

### Key Entities *(include if feature involves data)*

- **Generated Scanned PDF Artifact**: A single-page rasterized PDF written to `outputs/scanned_sample.pdf` (git-ignored) and reopened for structural and OCR verification.
- **Step 25 Lesson & Guide**: The standalone Step 25 script and its companion Korean guide explaining OCR verification, confidence scores, and accuracy checks.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Running Step 25 offline exits with code `0`, writes `outputs/scanned_sample.pdf`, reports `0` plain-text characters, prints OCR confidence score and exact-match result, and leaves `0` untracked files in `git status`.
- **SC-002**: 100% of offline automated tests (including Step 25 output verification and Markdown GFM checks) pass after the update.

## Assumptions

- **Distinct Roles of Step 25 vs. Step 48**: Step 25 focuses on generating a simulated scanned PDF into `outputs/` and verifying image-only structure + OCR accuracy/confidence, whereas Step 48 (`48_ocr_pdf_parser_base.py`) focuses on reading a pre-existing multi-page scanned PDF from `data/samples/sample_scanned.pdf`.
- **Git-Ignored Output Directory**: `outputs/` is already listed in `.gitignore`, making `outputs/scanned_sample.pdf` safe for repeated execution and testing.
