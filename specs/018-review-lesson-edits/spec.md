# Feature Specification: Curriculum Lesson Edit Triage and Disposition

**Feature Branch**: `018-review-lesson-edits`

**Created**: 2026-12-04

**Status**: Draft

**Input**: User description: "수업을 진행하면서, 교안 파일에 수정이 좀 있었어, 의도적인것도 있고, 의도하지 않은것도 있고, 실수도 있을거야, 검토하고, 수정 내역을 유지할지, 되돌릴지 판단하는 스펙 작성해줘"

## Clarifications

### Session 2026-12-04

- Q: How should modified non-lesson tooling and workflow configuration files (`.agents/skills/`, `.specify/`) in the workspace be handled during this cleanup? → A: Keep them strictly out of scope and untouched; only evaluate and apply dispositions to curriculum/lesson files.
- Q: When kept lesson code changes expand or alter classroom examples or outputs, how should companion lesson guides (`docs/*.md`) and verification criteria be handled? → A: Synchronize companion lesson guides (`docs/*.md`) and automated verification criteria to match all kept lesson changes.
- Q: What default disposition should be recommended when a lesson change lacks clear evidence of pedagogical improvement or bug fixing? → A: Recommend reverting ambiguous or unsubstantiated changes to the prior curriculum baseline by default.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Inventory and Classify Classroom Modifications (Priority: P1)

As a curriculum maintainer returning from live instruction, I want every modified lesson file and each distinct change block within those files to be inventoried and classified as an intentional pedagogical improvement, an unintended side effect, or an accidental mistake, with an explicit disposition decision (Keep, Keep with Correction, or Revert) and clear rationale.

**Why this priority**: Without an accurate, evidence-based inventory and classification of every change, keeping edits blindly risks preserving classroom typos or broken formatting, while reverting everything risks losing valuable live-teaching improvements.

**Independent Test**: Can be fully tested by reviewing all currently modified workspace files, producing a complete triage report that classifies 100% of lesson change blocks and separates non-lesson workspace changes, and verifying that every item has a concrete disposition and rationale.

**Acceptance Scenarios**:

1. **Given** a workspace containing uncommitted modifications made during live instruction, **When** the maintainer initiates a review, **Then** every modified file is categorized as either a lesson/curriculum file or a non-lesson workspace/tooling file.
2. **Given** a modified lesson file containing multiple change blocks, **When** each change block is evaluated against instructional intent and correctness, **Then** each block is classified as Intentional Improvement, Unintended Change, or Mistake, and assigned a disposition of Keep, Keep with Correction, or Revert.
3. **Given** a single lesson file that mixes a valid improvement (such as clearer stage numbering or richer multi-document classroom examples) with a formatting or spacing mistake, **When** triage is performed, **Then** the decision separates the valid improvement from the mistake rather than forcing an all-or-nothing choice.

---

### User Story 2 - Validate Kept Changes Against Curriculum Quality Standards (Priority: P2)

As an instructor teaching non-CS-major learners on a classroom projector, I want every modification proposed to be kept (or kept with correction) to be verified against the curriculum's established readability, pedagogical clarity, and functional authenticity standards before finalizing.

**Why this priority**: Classroom edits made on the fly often violate projector line-width limits, omit beginner-friendly Korean explanations, or drift out of sync with companion lesson guides. Catching these gaps ensures kept improvements match the quality of the existing curriculum.

**Independent Test**: Can be tested independently by evaluating all "Keep" and "Keep with Correction" candidates against projector readability limits, plain-language comment rules, stage-number consistency, companion guide alignment, and end-to-end execution checks.

**Acceptance Scenarios**:

1. **Given** a lesson change marked as Keep or Keep with Correction, **When** curriculum quality checks are applied, **Then** any line exceeding projector readability limits, inconsistent spacing, or missing beginner explanation is flagged for correction prior to final acceptance.
2. **Given** a lesson change that updates stage identifiers, example datasets, or exercise steps, **When** cross-checked against companion documentation and existing verification suites, **Then** any mismatch between the lesson exercise and its written guide or expected outcomes is identified and resolved.
3. **Given** an edit that appears to be an accidental typo, broken indentation, or unintended leftover, **When** evaluated against lesson objectives, **Then** it is marked Revert so that no regressions remain in the lesson material.

---

### User Story 3 - Apply Approved Dispositions and Restore a Clean Workspace (Priority: P3)

As a curriculum maintainer, I want approved Keep, Keep with Correction, and Revert decisions to be applied cleanly to the lesson files (alongside any required companion guide updates), while keeping non-lesson tooling changes isolated, so that the curriculum is verified and ready for the next class.

**Why this priority**: Triage only delivers lasting classroom value once approved decisions are safely applied, verified end-to-end, and separated from unrelated workspace changes.

**Independent Test**: Can be tested independently by applying the approved triage decisions, confirming all reverted hunks match the prior baseline, confirming all kept/corrected hunks pass full curriculum verification, and confirming no unintended lesson edits remain.

**Acceptance Scenarios**:

1. **Given** an approved triage plan with explicit Keep, Keep with Correction, and Revert items, **When** the disposition actions are executed, **Then** reverted changes are restored to their prior baseline and kept changes include any required readability or accuracy fixes.
2. **Given** non-lesson workspace modifications (such as authoring workflow or configuration updates), **When** lesson dispositions are applied, **Then** those non-lesson changes are handled separately according to their own scope and are never accidentally overwritten or conflated with lesson edits.
3. **Given** all approved lesson changes have been applied, **When** full curriculum verification is run, **Then** all lesson exercises, companion guides, and automated curriculum checks pass without errors or warnings.

---

### Edge Cases

- What happens when a single change block contains both an intentional instructional enhancement and an accidental whitespace, indentation, or line-length error?
- How should the review handle modifications to non-lesson workspace files (such as authoring templates or workflow configurations) that appeared in the same workspace alongside lesson edits?
- What happens when an intentional classroom edit changes sample data or output structure in a way that affects companion lesson guides or existing automated checks?
- How does the review handle an edit whose instructional intent is ambiguous (neither clearly an error nor clearly aligned with the lesson's learning objective)?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The review process MUST inventory 100% of uncommitted modifications in the workspace and partition them into lesson/curriculum files versus non-lesson workspace/tooling files.
- **FR-002**: Every distinct change block within modified lesson files MUST be classified into one of three categories: Intentional Improvement, Unintended Change, or Mistake.
- **FR-003**: Every distinct change block within modified lesson files MUST receive an explicit disposition recommendation—Keep, Keep with Correction, or Revert—supported by verifiable evidence (instructional value, correctness, and adherence to curriculum standards); ambiguous or unsubstantiated edits MUST default to a Revert recommendation.
- **FR-004**: Any change block recommended as Keep or Keep with Correction MUST be evaluated against curriculum standards, including projector line-width readability, plain-Korean beginner comment clarity, stage-identifier consistency, authentic execution behavior, and companion guide alignment.
- **FR-005**: Mixed change blocks (containing both valid pedagogical improvements and formatting/syntax errors) MUST support partial retention (Keep with Correction) rather than binary keep-all or revert-all outcomes.
- **FR-006**: No lesson modification SHALL be permanently applied or reverted until the triage judgment has been reviewed and approved by the curriculum maintainer.
- **FR-007**: After approved dispositions are applied, companion lesson guides (`docs/*.md`) and verification expectations MUST be synchronized with any kept example or output changes, and all modified lesson files MUST pass full curriculum verification (syntax/execution validity, automated curriculum checks, and guide formatting checks).
- **FR-008**: Non-lesson workspace/tooling modifications (e.g., `.agents/skills/`, `.specify/`) MUST be explicitly reported as out of scope and left untouched in the working tree when applying lesson triage dispositions.

### Key Entities

- **Modified File**: A workspace item with uncommitted changes, categorized by role (lesson script, companion guide, or non-lesson tooling/configuration).
- **Change Hunk**: A contiguous modification unit within a Modified File, evaluated for intent, correctness, and readability.
- **Triage Disposition**: The decision assigned to a Change Hunk (`Keep`, `Keep with Correction`, or `Revert`), along with its classification and rationale.
- **Curriculum Quality Gate**: The set of verifiable classroom standards (projector line width, beginner-friendly Korean comments, stage consistency, authentic behavior, and guide alignment) that kept changes must satisfy.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of modified workspace files and 100% of change blocks in modified lesson files are inventoried, classified, and assigned a disposition with zero unreviewed changes left behind.
- **SC-002**: 100% of change blocks marked Keep or Keep with Correction satisfy all curriculum quality gates (zero projector line-width violations, zero syntax/indentation errors, and full stage-identifier consistency) before finalization.
- **SC-003**: 100% of identified accidental mistakes and unintended edits are reverted or corrected without losing any verified intentional classroom improvements.
- **SC-004**: After applying approved dispositions, 100% of automated curriculum checks and lesson execution verifications pass with zero failures.

## Assumptions

- The scope of "교안 파일 (curriculum/lesson files)" covers learner-facing lab exercises, helper modules, sample data, and companion Markdown guides (`docs/*.md`, `README.md`), while authoring-tool or spec-workflow configuration updates present in the workspace are treated as non-lesson changes to be separated.
- All triage judgments are presented for maintainer confirmation before destructive revert or file-modification actions are executed.
- Existing curriculum standards (such as the 79-character projector line limit, beginner-friendly Korean comments, English code identifiers, and GitHub Flavored Markdown compliance) remain the authoritative baseline for deciding Keep vs. Keep with Correction vs. Revert.
