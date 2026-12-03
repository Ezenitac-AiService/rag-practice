# Feature Specification: Incremental Beginner-Friendly Korean Comments Across Curriculum Stages

**Feature Branch**: `015-incremental-korean-comments`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: User description: "32단계에서, 훈련생들이 새로 배운 스트림릿에 대해서 전혀 모르기 때문에, 주석을 추가했어, 33단계에, 추가된 부분에 대해서 32단계 정도의 주석을 추가해줘, 32단계에 이미 설명된 내용은 생략해도 좋아, 이런식으로 각 단계에 처음 나오는 내용은 구체적이고 자세하고, 친절하고, 쉬운 한국어 주석을 추가하고, 그 다음단계에서는 중복은 생략하고, 새로운 부분에 대해서 설명하는 주석을 추가하는 작업의 스펙을 작성해줘"

## Clarifications

### Session 2026-12-03

- Q: 이후 단계(`33`~`64` 등)에 이미 이전 단계에서 설명된 개념의 장황한 중복 주석이 들어 있는 경우 어떻게 처리할까요? → A: 이전 단계와 중복되는 장황한 주석은 생략/간소화하되, 어느 단계의 어떤 파일에서 설명했는지 짧은 파일명 참조(예: `32_streamlit_chatbot.py 참고`)를 남기고, 해당 단계의 신규 개념 주석만 상세히 작성한다.
- Q: 이번 스펙(`015`)에서 실제로 코드를 열어 누적 주석을 보강·정리할 대상 범위는 어디까지로 잡을까요? → A: `11`~`64` 전체 24개 실습 파일을 전수 점검하되, `11`~`32`는 누락·중복 검증 위주로 확인하고 `33`~`64`를 집중 보강한다.
- Q: `33`~`64`단계에 신규 개념 주석을 추가할 때, 주석 작성 밀도와 대상 기준을 어디까지로 제한할까요? → A: 신규 핵심 개념·새 라이브러리/위젯·비직관적 설정·설계 이유(Why)와 더불어 기본 문법만 배운 훈련생이 처음 접하는 중급 파이썬 문법/관용구(예: `:=`, `@dataclass`, 데코레이터, 컴프리헨션 등)의 최초 등장 시점에만 상세 한국어 주석을 작성하고, 자명한 기초 문법/단순 `import` 반복 주석은 생략한다.
- Q: Streamlit 기초 위젯(`st.set_page_config`, `st.session_state`, `st.chat_message`, `st.chat_input`)에 대해 `33`단계 이후 파일에서 남길 "이전 단계 참조 파일명"은 `31_streamlit_ui_base.py`와 `32_streamlit_chatbot.py` 중 어느 쪽으로 통일할까요? → A: `32_streamlit_chatbot.py`를 Streamlit 기초 주석 기준 파일로 통일해 `33`~`64`단계에서 일관되게 `32_streamlit_chatbot.py 참고`로 표기한다.
- Q: 프로젝터 가독성(줄 길이)과 누적 주석 원칙(`SC-001`~`SC-002`)의 완료 여부는 어떤 객관적 기준으로 검증할까요? → A: 주석 줄 길이 `79`자 이하 줄바꿈 준수 + 개념 최초 등장 지도 기반 단계별 감사 + `py_compile` 및 전체 테스트 통과로 객관적 검증을 수행한다.
- Q: "Streamlit에서 사용자가 올린 파일을 서버에서 받아 저장·확인만 하는 기초 실습"을 이번 스펙(`015`)에 포함할까요, 아니면 별도 스펙으로 분리할까요? → A: `015`는 누적 한국어 주석 보강만 수행(`34_web_doc_upload_rag.py`의 `st.file_uploader`·`UploadedFile`·`getvalue()` 상세 주석 포함)하고, 파일 수신·저장 기초 단계 신설은 별도 스펙(`016`)으로 분리한다.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Detailed First-Appearance Korean Comments for Step 33 New Concepts (Priority: P1)

As a non-CS-major vocational learner moving from Step 32 (basic Streamlit chatbot) to Step 33 (Streamlit PDF RAG chatbot), I want every newly introduced concept in Step 33—such as resource caching, sidebar controls, session reset rerun, vector retriever connection, source citation assembly, and the collapsible RAG Triad self-evaluation panel—explained in concrete, friendly, plain Korean at the same depth as Step 32, while omitting explanations already covered in Step 32, so that I can focus on new RAG-web integration concepts without repetitive clutter.

**Why this priority**: Step 33 is the immediate example requested by the user and bridges basic chat UI (Step 32) with full document-grounded RAG web applications.

**Independent Test**: Inspect Step 33 source comments alongside Step 32 to verify that Step 32 basics are not redundantly re-explained, while every newly introduced Step 33 construct has clear, beginner-accessible Korean comments, and all Step 33 automated tests continue to pass.

**Acceptance Scenarios**:

1. **Given** a learner who has completed Step 32 (`st.set_page_config`, `st.session_state`, `st.chat_message`, `st.chat_input`, `invoke_with_fallback`), **When** they read Step 33, **Then** those already-explained basics are not cluttered with duplicate tutorials, while newly introduced Step 33 concepts (resource caching, conditional vector store loading vs. first-time indexing, retriever creation, sidebar reset/rerun, source footer extraction, and the RAG Triad self-evaluation panel) are thoroughly explained in plain Korean.

---

### User Story 2 - Curriculum-Wide Incremental Commentary Principle Across All Stages (Priority: P2)

As a learner progressing sequentially from Stage 11 through Stage 64, I want every curriculum stage to follow a consistent "explain thoroughly on first appearance, omit duplicates in later stages, explain only newly introduced concepts" commenting standard, so that each stage teaches new ideas clearly without overwhelming me with repeated explanations of earlier steps.

**Why this priority**: Applying the incremental commentary rule consistently across the entire 24-lesson curriculum ensures cohesive pedagogical progression from foundational CLI scripts through multimodal and voice RAG apps.

**Independent Test**: Audit all curriculum lesson stages (`11`–`64`) against a first-appearance concept map and confirm each stage explains its newly introduced concepts in plain Korean while keeping repeated boilerplate concise.

**Acceptance Scenarios**:

1. **Given** any lesson script in Stages `11`–`64`, **When** a new library feature, UI widget, data flow, or RAG technique appears for the first time in the curriculum, **Then** it includes concrete, beginner-friendly Korean comments explaining both *what* it does and *why* it is needed.
2. **Given** a lesson script that reuses concepts already explained in an earlier stage, **When** a learner reads that script, **Then** earlier-stage explanations are omitted or kept to a brief reminder, keeping visual focus on what is new in the current stage.

---

### User Story 3 - Zero Behavioral Regression & Comment-Only Safety (Priority: P3)

As a curriculum maintainer, I want comment-enrichment updates across all curriculum scripts to preserve 100% of existing runtime behavior, UI layouts, and test results, so that adding pedagogical explanations never breaks runnable exercises.

**Why this priority**: Learners depend on every lesson running identically before and after documentation/comment improvements.

**Independent Test**: Run full repository syntax compilation and automated regression tests after comment updates and confirm zero failures.

**Acceptance Scenarios**:

1. **Given** updated Korean comments across curriculum scripts, **When** strict syntax compilation and all automated offline tests run, **Then** 100% of checks pass with zero behavioral changes or regressions.

---

### Edge Cases

- **Unavoidable Technical Terms**: When technical terms (e.g., caching, rerun, retriever, metadata, session state, RAG Triad) appear for the first time, comments MUST explain them inline using everyday analogies or plain Korean rather than assuming CS background.
- **Line Width & Readability**: Comments MUST wrap cleanly at or below `79` characters per line so they remain readable on classroom projector displays without horizontal scrolling or code distortion.
- **Cross-Reference Without Duplication**: When a later stage slightly adapts an earlier concept (e.g., `temperature=0.0` for factual RAG vs. `0.3` for chat), comments SHOULD explain only the new parameter difference rather than repeating the entire concept from scratch.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Every curriculum lesson script MUST follow an incremental Korean commenting rule: concepts appearing for the first time in the curriculum—including new libraries/widgets, non-obvious parameters, design rationale (*why*), and intermediate Python idioms beyond basic syntax (e.g., walrus operator `:=`, `@dataclass`, decorators, nested comprehensions)—MUST receive detailed, friendly, plain-Korean comments explaining *what* the code does and *why* it is written that way, while omitting trivial basic-syntax/boilerplate comments and replacing duplicate explanations of earlier-stage concepts with a concise one-line stage/filename pointer.
- **FR-002**: Step 33 MUST receive Step-32-depth plain-Korean comments covering all constructs newly introduced relative to Step 32 (including resource caching, conditional vector store load/build, retriever conversion, sidebar controls and rerun, RAG prompt binding, source citation extraction, and the RAG Triad self-evaluation expander), while omitting duplicate explanations of Step 32 basics.
- **FR-003**: All `24` curriculum scripts (`11`–`64`) MUST be audited against a first-appearance concept baseline: Stages `11`–`32` MUST be checked for missing or redundant explanations, and Stages `33`–`64` MUST be thoroughly enriched for newly introduced concepts while replacing duplicate boilerplate with concise earlier-filename references.
- **FR-004**: Comment additions and refinements MUST preserve all existing functional logic, identifiers, docstrings, and learner-facing outputs with zero behavioral regressions.
- **FR-005**: All curriculum scripts MUST pass strict syntax/bytecode compilation and all automated repository tests with zero failures after comment updates.

### Key Entities

- **Concept First-Appearance Map**: A stage-ordered mapping identifying which curriculum stage (`11`–`64`) first introduces each technical concept, widget, or RAG mechanism so later stages omit duplicate tutorials.
- **Incremental Stage Commentary**: Beginner-friendly Korean inline comments scoped strictly to concepts newly introduced (or meaningfully adapted) in a given lesson file.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `100%` of newly introduced constructs in Step 33 (including intermediate Python idioms such as `@dataclass` and new Streamlit/RAG APIs) have concrete, plain-Korean comments (`<= 79` characters per line) explaining *what* and *why*, with `0` redundant Step-32-level re-explanations of basic chat UI widgets (using concise `32_streamlit_chatbot.py` pointers instead).
- **SC-002**: `100%` of curriculum lesson scripts (`24` files across Stages `11`–`64`) are audited against a documented Concept First-Appearance Map and satisfy the incremental commenting and `<= 79`-character line-wrapping rules.
- **SC-003**: `100%` of strict bytecode compilation checks and automated offline repository tests pass with `0` regressions after comment updates.

## Assumptions

- Step 32 (`32_streamlit_chatbot.py`) serves as the canonical baseline and pointer target for beginner-friendly Korean comment depth on basic Streamlit chat concepts (`st.set_page_config`, `st.session_state`, `st.chat_message`, `st.chat_input`, `:=` walrus operator).
- Existing automated tests (`test_lab_outputs.py`, `test_rag_grounding.py`, etc.) cover runtime and UI behavior, so verifying zero regressions requires no changes to application logic.
- Adding a new standalone lesson script for Streamlit file upload reception and server-side saving (`33` → `34` bridge) is explicitly out of scope for `015` and deferred to a separate follow-up feature; meanwhile, `34_web_doc_upload_rag.py` MUST thoroughly explain `st.file_uploader`, `UploadedFile`, and `getvalue()` in plain Korean.
