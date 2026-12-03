# Feature Specification: Streamlit File-Upload Base Step & Curriculum Steep-Jump Subdivision Audit

**Feature Branch**: `016-streamlit-upload-base-and-step-audit`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: User description: "아까 이야기했던, 스트림릿을 이용해 훈련생들이 파일을 올리고, 그걸 서버가 받아서 저장하는 기초 실습 단계 추가하는 스펙. 이 기초 실습 단계뿐 아니라 다른 실습들도, 각 단계가 새로운 개념이나 기법, 방법을 바로 앞 단계에 적용해서 난이도가 급격히 올라가는게 있는지 검토 작업도 수행, 더 단계를 세분화 할 부분이 있으면 제안해줘"

## Clarifications

### Session 2026-12-03

- Q: `33`→`34` 파일 업로드·저장 기초(`34_streamlit_file_upload_base.py`) 외에, 위 후보 중 어느 구간까지 신규 브리지 단계를 신설해 세분화할까요? → A: `33`→`34` (파일 업로드·저장 기초: `34_streamlit_file_upload_base.py` 신설 → `35_web_doc_upload_rag.py` 순번 이동)와 `22`→`23` (PDF→마크다운·헤더 청킹 기초: `23_markdown_pdf_base.py` 신설 → `24_modern_pdf_rag.py` 순번 이동) 2개 구간을 세분화 신설하고, `README.md`·`docs/*.md`·테스트 참조를 일괄 갱신한다.
- Q: `34_streamlit_file_upload_base.py`에서 사용자가 업로드한 파일을 서버에 저장할 때, 저장 경로와 파일 관리 범위는 어떻게 구성할까요? → A: `outputs/stage34_uploads/` 폴더에 파일명 정제(`Path(name).name`) 후 저장하고, 저장 파일 목록/크기 표시 및 저장 폴더 초기화 버튼을 제공한다.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Streamlit File Upload & Server-Side Save Base Step (Priority: P1)

As a non-CS-major vocational learner moving from a pre-indexed web RAG chatbot (Step 33) toward an interactive document-upload RAG app (Step 34), I want a dedicated foundational practice step where I only upload a file in Streamlit, inspect its received metadata on the server, and save the uploaded bytes to a local folder—without chunking, embeddings, or vector databases yet—so that I clearly understand how browser file upload works before combining it with RAG.

**Why this priority**: Unlike Stages 4x, 5x, and 6x (which each have a `Base` script before RAG integration), Stage 3x currently jumps directly from a fixed-PDF chatbot (Step 33) to full upload + parse + FAISS indexing + RAG Q&A (Step 34).

**Independent Test**: Run the new Streamlit file-upload base app, upload a local sample file, verify the server displays its filename/size/type and saves it to the designated upload directory, and verify automated `AppTest` checks pass offline.

**Acceptance Scenarios**:

1. **Given** a learner running the new Streamlit file-upload base app, **When** they select and upload a sample file (e.g., `.txt` or `.pdf`), **Then** the app displays the received file's name, byte size, and MIME type and allows saving the raw bytes to a local practice directory.
2. **Given** a saved file in the practice directory, **When** the page reruns or the learner inspects the saved-files list, **Then** the saved file appears in the list without invoking any LLM, embedding model, or vector store.

---

### User Story 2 - Curriculum-Wide Steep-Jump Audit & Subdivision Proposal (Priority: P2)

As a curriculum designer, I want a systematic audit of all `11`–`64` lesson transitions to identify any other steps where multiple new concepts are introduced simultaneously onto the prior step, along with concrete subdivision proposals, so that non-CS learners experience smooth incremental difficulty throughout the entire course.

**Why this priority**: Ensuring consistent pacing across all 6 stages prevents hidden cognitive-load cliffs outside Stage 3x.

**Independent Test**: Review the generated audit & subdivision proposal against all `11`–`64` lesson files to confirm every stage transition is evaluated with concrete evidence and actionable subdivision options.

**Acceptance Scenarios**:

1. **Given** the current `11`–`64` curriculum sequence, **When** each step-to-step transition is audited for newly introduced libraries, concepts, and patterns, **Then** all steep-jump candidates (including `22`→`23`, `32`→`33`, and `15`→`21`) are documented with rationale and concrete subdivision proposals.

---

### User Story 3 - Curriculum Alignment & Automated Verification (Priority: P3)

As a curriculum maintainer, I want the new Streamlit file-upload base step, its companion lesson guide, `README.md` roadmap, and automated tests (`AppTest`, GFM Markdown validation, bytecode compilation) to stay completely aligned with zero regressions.

**Why this priority**: Adding a lesson step must integrate cleanly with existing test gates (`test_lab_outputs.py`, `test_markdown_gfm.py`).

**Independent Test**: Run repository syntax compilation and automated tests after adding the new step and confirm zero failures.

**Acceptance Scenarios**:

1. **Given** the new file-upload base script and companion lesson Markdown file, **When** repository automated tests run, **Then** all UI rendering, upload-save interaction, GFM Markdown, and regression checks pass with zero failures.

---

### Edge Cases

- **Duplicate or Unsafe Filenames**: Saving uploaded files MUST sanitize filenames (e.g., stripping directory traversal segments via basename extraction) and handle overwriting or listing safely.
- **Empty or Unselected Upload**: Attempting to trigger save or preview before selecting a file MUST NOT crash and MUST show clear Korean guidance.
- **Numbering & Existing Step Continuity**: Whenever a stage is subdivided with a new bridge step, sequential numbering within that stage MUST be reassigned cleanly (e.g., `34_streamlit_file_upload_base.py` before `35_web_doc_upload_rag.py`), and all companion `docs/*.md`, cross-references, `README.md` roadmap entries, and automated tests MUST be updated to match the new numbering.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The curriculum MUST include a standalone Streamlit file-upload and server-save base practice script (`34_streamlit_file_upload_base.py`) that demonstrates file selection, server-side metadata inspection (filename, size, type), saving sanitized uploaded bytes (`Path(name).name`) to `outputs/stage34_uploads/`, listing saved files with sizes, and clearing the upload folder—without invoking chunking, embeddings, vector stores, or LLMs.
- **FR-002**: The new practice script MUST include a companion Korean lesson guide in `docs/` following the repository's GFM and intro-diagram standards, and MUST be linked in `README.md`.
- **FR-003**: A curriculum-wide steep-jump audit MUST evaluate all stage transitions (`11`–`64`), confirming that `4x`/`5x`/`6x` already have `Base` steps and `15`→`21` reuses `15`'s FAISS index smoothly, while flagging `22`→`23` and `33`→`34` for subdivision.
- **FR-004**: `016` MUST implement both confirmed bridge steps—(1) a PDF-to-Markdown & header-splitting base script (`23_markdown_pdf_base.py`) before the modern PDF RAG script (`24_modern_pdf_rag.py`), and (2) the Streamlit file-upload & server-save base script (`34_streamlit_file_upload_base.py`) before the session-upload RAG script (`35_web_doc_upload_rag.py`)—and MUST reassign numbering and update all companion `docs/*.md`, cross-references, `README.md`, and automated tests.
- **FR-005**: All new and existing scripts and docs MUST pass automated UI (`AppTest`), GFM Markdown, strict compilation, and offline regression tests with zero failures.

### Key Entities

- **File Upload Base Practice**: A standalone Streamlit app receiving uploaded bytes, sanitizing the filename, persisting to a practice upload directory, and displaying saved-file state.
- **Transition Steepness Audit**: A structured evaluation of `(previous_step, next_step, newly_introduced_concepts, severity, subdivision_proposal)` across `11`–`64`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Learners can upload a file in the new base app, inspect its metadata, and verify it is saved on the server in under `10` seconds without any LLM or vector-store setup.
- **SC-002**: `100%` of stage transitions across `11`–`64` are audited for steep difficulty jumps, with concrete subdivision proposals documented for every flagged transition.
- **SC-003**: `100%` of repository automated checks (including the new upload-base `AppTest`, GFM doc count/diagram checks, and `py_compile`) pass with `0` failures.

## Assumptions

- Existing stages `41`/`43`/`51`/`53`/`61` already serve as `Base` steps for their respective stages, whereas Stage `3x` is missing a `Base` step specifically for file upload & server storage before `34_web_doc_upload_rag.py`.
