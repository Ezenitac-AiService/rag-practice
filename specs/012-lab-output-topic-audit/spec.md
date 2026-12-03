# Feature Specification: Lab Actual Output vs. Lesson Topic Audit & Alignment

**Feature Branch**: `012-lab-output-topic-audit`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: User description: "대화 이력을 검토해봐, 분명 수렴검증과 테스트 코드로 실습 코드들이 동작한다는것은 검증했지만 출력 내용에 대한 검토와 검증이 없어서 계속 작업이 진행되고 있어, 이번 단계는, 각 실습 단계의 실제 출력이 해당 단계의 실습 주제를 확인할 수 있는 내용인가를 검증하는 작업이야 스펙 작성해줘"

## Clarifications

### Session 2026-12-03

- Q: 24개 실습의 실제 출력을 전수 검증한 뒤 출력 결함(Gap)이 발견되면, 이번 작업(`012`)에서 보완 수정까지 바로 진행할까요, 아니면 감사 보고서 작성까지만 진행할까요? → A: 24개 전체 실제 출력 감사 + 발견된 출력·교안 결함 보완 수정 및 재검증까지 이번 작업에서 모두 완료한다.
- Q: Streamlit 웹 실습 10개(`31`–`34`, `42`, `44`, `52`, `54`, `63`–`64`)의 실제 출력·화면 동작은 어떤 방식으로 검증할까요? (FR-001) → A: 10개 웹 앱 모두 Streamlit 앱 테스트(`AppTest`)로 실제 렌더링·응답·출처·오디오 출력을 전수 검증하고, 대표 앱은 실제 브라우저로 추가 점검한다.
- Q: 24개 실습을 실행할 때 23단계 외의 다른 실습에서도 `DeprecationWarning`이나 `RapidOCR` 미설치 경고 같은 노이즈가 출력되면 Output Gap으로 잡아 함께 제거할까요? → A: 함께 제거하며, 관련 안내 사항을 해당 실습 교안(`docs/*.md`)에도 함께 반영한다.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Actual Output vs. Lesson Topic Audit Across All 24 Labs (Priority: P1)

As an instructor or curriculum maintainer, I want every one of the 24 lab steps (`11`–`64`) to be executed and its **actual runtime output** (console text, generated artifacts/audio, or interactive web UI responses) audited directly against its lesson topic and learning objectives (`docs/11_*.md`–`docs/64_*.md`), so that we have verifiable evidence of whether learners can actually *see and confirm* the lesson's core concept from what the program outputs.

**Why this priority**: Passing unit tests or exiting with code `0` only proves code runs without crashing; it does not catch pedagogical output gaps (such as empty `{}` metadata in Step 23, missing source citations claimed by a lesson guide, opaque numbers without labels, or noisy warnings) that confuse non-CS trainees.

**Independent Test**: Execute each of the 24 labs (`11`–`64`, grouped by CLI labs and Streamlit web labs), capture its real observed output, compare it line-by-line against that lesson's `## 학습 목표` and core topic, and record a per-step Pass / Gap verdict with concrete evidence.

**Acceptance Scenarios**:

1. **Given** any CLI lab (`11`–`15`, `21`–`23`, `41`, `43`, `51`, `61`–`62`), **When** the script is executed with real inputs (including interactive/stdin prompts where applicable), **Then** its actual terminal output and generated files are captured and evaluated against every learning objective in its corresponding `docs/*.md` guide.
2. **Given** any Streamlit web lab (`31`–`34`, `42`, `44`, `52`, `54`, `63`–`64`), **When** the app is rendered/driven with representative inputs (text queries, file uploads, category selection, food/non-food images, TTS toggles), **Then** its rendered output messages, citations, error/refusal notices, and audio player state are evaluated against its lesson objectives.
3. **Given** all 24 labs have been audited, **When** reviewing the audit report, **Then** every step has an explicit status (`Aligned` or `Gap Found`), observed output evidence, and a clear explanation of any mismatch between actual output and lesson topic.

---

### User Story 2 - Remediate Output Gaps Where Lesson Topics Are Not Visible (Priority: P2)

As a non-CS-major vocational trainee running each lab in sequence, I want any lab whose actual output fails to clearly demonstrate its advertised topic (for example, missing page/source citations, uninformative raw dumps, missing comparison signals, or misleading warnings) to be improved—or its lesson guide aligned—so that every step's output unmistakably proves the concept being taught.

**Why this priority**: Identifying output gaps without fixing misleading or incomplete outputs leaves trainees stuck with the same confusion that prompted the Step 23 fix.

**Independent Test**: For every lab flagged as `Gap Found` in User Story 1, apply the targeted output improvement, re-run that lab, and verify its new observed output clearly demonstrates all learning objectives for that step.

**Acceptance Scenarios**:

1. **Given** a lab whose actual output omits a key learning signal described in its `docs/*.md` guide (e.g., source/page attribution, similarity scores, category isolation proof, or TTS RTF/sanitization check), **When** the output is enhanced (or doc expectation aligned if the omission was intentional), **Then** re-running the lab visibly displays that signal in beginner-friendly Korean.
2. **Given** a lab that emits noisy warnings or raw unreadable dumps that obscure the lesson topic, **When** remediated, **Then** the output stays concise, readable on a classroom projector, and focused on the lesson's core concept.

---

### User Story 3 - Repeatable Output-Topic Verification & Regression Safety (Priority: P3)

As a course maintainer, I want repeatable verification checks confirming that key pedagogical output signals remain present across the curriculum and that all existing automated tests and compile checks continue to pass after any output improvements.

**Why this priority**: Ensures future edits do not silently strip pedagogical output signals (like citations, refusals, or comparison summaries) or break existing functionality.

**Independent Test**: Run automated output-contract / regression tests and full repository checks, confirming 100% pass with zero skipped or relaxed assertions.

**Acceptance Scenarios**:

1. **Given** all remediated labs, **When** the full repository compile check and automated test suite execute, **Then** 100% of tests pass with zero failures.
2. **Given** the completed audit and output-alignment checks, **When** spot-checking any lab from `11` to `64`, **Then** its actual output matches both its automated assertions and its `docs/*.md` learning objectives.

---

### Edge Cases

- **Interactive CLI Loops (`22`, `61`, etc.)**: Some CLI scripts wait for `input()` (e.g., interactive Q&A loops or voice prompt input). Verification MUST supply deterministic non-interactive test inputs (via stdin piping or test harness) so scripts run cleanly to completion and print real responses.
- **External API Rate Limits / Offline Mode**: Labs calling Groq/Ollama (`11`, `21`–`23`, `32`–`34`, `42`, `44`, `52`–`54`, `63`–`64`) may run under Groq API or local Ollama fallback depending on `.env` and quota. Output audit MUST account for either real provider (`groq` or `ollama`) without mocking.
- **Streamlit Browser/Headless Execution (`31`–`34`, `42`, `44`, `52`, `54`, `63`–`64`)**: Web labs cannot be verified solely by `py_compile`; verification MUST drive all 10 web apps via Streamlit `AppTest` to genuinely observe rendered chat replies, `**참고 출처:**`, sidebar controls, and `st.audio` outputs, plus a live browser spot-check on representative apps (e.g., `64`).
- **Already-Verified Baseline (`23`)**: Step `23` (`23_modern_pdf_rag.py`) was recently updated in Features `010`/`011` and should be confirmed `Aligned` in the audit without redundant rework.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The audit MUST inspect and execute all 24 curriculum labs (`11` through `64`) and capture real observed output evidence (CLI stdout/files or Streamlit rendered outputs) rather than relying solely on unit tests or static code inspection.
- **FR-002**: For each of the 24 labs, the audit MUST compare the actual observed output against the corresponding `docs/*.md` `## 학습 목표` and `## 단계별 실습` verification criteria, recording an explicit `Aligned` or `Gap Found` verdict with quoted output evidence.
- **FR-003**: Every `Gap Found` item MUST classify whether the mismatch is an **Output Gap** (the script fails to display a key topic signal, emits confusing third-party warnings such as `DeprecationWarning` or `RapidOCR`, or produces unclear formatting) or a **Doc Alignment Gap** (the lesson guide describes output behavior differently from the intended lab design).
- **FR-004**: Confirmed **Output Gaps** (including confusing third-party warnings across any of the 24 labs) MUST be remediated in the corresponding lab script (using beginner-friendly Korean labels and concise terminal/UI formatting) and re-executed to verify the improved actual output.
- **FR-005**: Confirmed **Doc Alignment Gaps** and helpful learner notices regarding cleaned warnings/output behavior MUST be updated in the corresponding `docs/*.md` guide while preserving its introduction Mermaid diagram and GFM/CommonMark compliance.
- **FR-006**: All remediations MUST preserve authentic execution (no mocked outputs, no hardcoded answers) and adhere to beginner pedagogical clarity.
- **FR-007**: Automated tests MUST verify key pedagogical output signals and ensure 100% pass across all existing and new tests after any code or doc updates.

### Key Entities

- **Lab Output Audit Record**: Per-step assessment entry (`step_id`, `script_path`, `doc_path`, `lesson_objectives`, `observed_output_summary`, `verdict: Aligned | Gap Found`, `gap_details`).
- **Pedagogical Output Signal**: A concrete, learner-visible element in actual program output that demonstrates the step's topic (e.g., chunk overlap stats, vector dimensions, cosine similarity scores, top-k retrieval results, page/source citations, out-of-scope refusal, category isolation, Vision dish identification, TTS audio/RTF).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of curriculum labs (`24` out of `24` steps, `11`–`64`) have captured real execution output evidence compared against their `docs/*.md` learning objectives.
- **SC-002**: 100% of identified `Gap Found` discrepancies between actual output and lesson topic are resolved and re-verified with fresh execution output (`0` unresolved gaps remaining).
- **SC-003**: Every lab's actual output visibly demonstrates its step-specific core topic in beginner-friendly Korean without misleading warnings or unexplained raw dumps.
- **SC-004**: 100% of repository bytecode compile checks and automated tests pass after all remediations.

## Assumptions

- Both User Story 1 (full 24-step output audit) and User Story 2 (remediating any discovered output/doc gaps and re-verifying) are explicitly confirmed in scope for Feature `012`.
- Live execution of all 24 labs assumes the local `uv` environment, `.env` (Groq or local Ollama), and bundled datasets (`car_prices.xlsx`, `전자정부웹사이트UIUX가이드라인.pdf`, `data/samples/`, `data/wine_wiki_articles.json`) are available as already configured in this workspace.
