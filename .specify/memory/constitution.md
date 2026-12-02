# 27-RAG Vocational Curriculum Constitution

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT",
"RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as
described in BCP 14 [RFC2119] [RFC8174] when, and only when, they appear in all capitals, as shown
here.

## Core Principles

### I. Target Audience & Pedagogical Clarity

This project reviews and updates instructional materials and lab code for a vocational training
course preparing entry-level developers. Target learners are non-CS-major job seekers with a high
school diploma or higher. All curriculum updates and exercises MUST follow incremental difficulty
progression, MUST NOT assume prior computer science theory, and MUST explain unavoidable technical
terms inline in plain language (within Korean comments for learner-facing code).

### II. Evidence-Based Decisions (NON-NEGOTIABLE)

Every technical, architectural, and pedagogical decision MUST be grounded in verifiable evidence
obtained through research tools before action is taken. Accepted sources are official references,
official guides, exemplary implementations, and established industry trends. Agents MUST NOT rely on
assumptions, memory alone, or unilateral unverified judgment.

### III. Authentic Implementation (NON-NEGOTIABLE)

Lab code implementations MUST demonstrate real, functional behavior using the intended libraries,
APIs, and data flows. Mock implementations, hardcoded outputs, and workaround logic written solely
to pass tests MUST NOT be used in lab code. Deterministic tests SHOULD use real local inputs and
small real fixtures (e.g., local sample documents or vector stores) rather than fake or stubbed
implementations.

- **Recorded Real-Response Exception (API Cost & Stability)**: For external operations whose
  results do not change over a short window (such as weather forecast APIs) or to manage paid API
  costs, tests MAY record the response from an initial real API call and replay that saved response
  during subsequent test runs instead of invoking the live API. Recorded fixtures MUST originate
  from an actual API response and MUST scrub secrets (API keys, tokens, PII) before storage; tests
  replaying them MUST NOT alter or hardcode the lab implementation itself. Recorded fixtures SHOULD
  be refreshed periodically or when upstream API schemas change.

### IV. Pragmatic Test-Driven Development (TDD)

Verification MUST follow Test-Driven Development (TDD) scaled to instructional complexity:

- **Short Procedural Scripts**: Single-file sequential scripts kept concise for beginner difficulty
  pacing—without custom function/class abstractions, branching pipelines, or multi-module
  orchestration—MAY be verified by executing the script and inspecting its actual runtime output.
- **Modular & Multi-Step Lab Code**: Lab code that defines reusable functions, classes, branching
  pipelines, or multi-component integrations MUST have failing automated tests written before
  implementation, followed by authentic implementation and verification across unit, integration,
  boundary, and error-path cases. Thin lesson entry scripts whose reusable logic lives in
  TDD-verified shared helper modules MAY be verified via real integration execution once those
  helper modules pass their automated tests. External LLM/API integration tests MUST execute
  against real configured endpoints (or replay recorded real responses under Principle III) and MAY
  be separated by test markers when credentials are absent, without altering or mocking the lab
  implementation.

### V. Multilingual & Pedagogical Code Standards

Language usage MUST remain strictly separated by artifact role as defined in the
`Language & Documentation Standards` section below. Lab code syntax and identifiers MUST default to
English, paired with beginner-friendly Korean comments that explain *why* each step exists and *what*
key operations do. Domain datasets, sample queries, and learner-facing RAG prompts or outputs MAY
use Korean when appropriate for the exercise. All learner-facing Markdown (`README.md`, `docs/*.md`)
MUST render cleanly under GitHub Flavored Markdown (GFM / CommonMark) without broken fences or
exposed emphasis delimiters.

## Language & Documentation Standards

| Artifact / Channel | Required Language | Verifiable Standard |
| --- | --- | --- |
| User conversation, Q&A | Korean | Direct, clear, and responsive to user intent |
| Git commit messages | Korean | Specific, detailed, and friendly summary of changes |
| Lab & test code (syntax & identifiers) | English | Idiomatic naming; avoid cryptic, non-standard abbreviations |
| Lab & test code comments | Korean | Specific, friendly, non-major-accessible explanations |
| Reasoning, specs, plans, docs | English | Concise, declarative, BCP 14-compliant prose |

### GitHub Flavored Markdown (GFM) & Korean Rendering Rules

GitHub renders Markdown using CommonMark-compliant GFM rules, which strictly enforce indentation
and flanking delimiter boundaries. Every Korean Markdown document (`README.md`, `docs/*.md`) MUST
comply with the following rules:

1. **List-Scoped Code Fence Indentation**: Fenced code blocks (` ``` `) inside list items MUST
   maintain the list's continuation indentation on every line or be placed at top level (0-space
   indentation). Unindented lines inside a list-scoped fence close the list early and cause the
   closing fence to open a new top-level code block, swallowing subsequent prose.
2. **No Nested or Multi-Asterisk Emphasis (`*{3,}`)**: Emphasis markers MUST NOT nest or use
   three or more consecutive asterisks (`***`, `****`), which break under CommonMark's flanking and
   multiple-of-3 delimiter rules. Use single-level `**...**`.
3. **Punctuation + `**` + Korean Particle Boundaries**: Under CommonMark right-flanking rules,
   a closing `**` preceded by punctuation (`)`, `"`, `'`, `` ` ``, `.`, `%`, etc.) and
   immediately followed by a Korean particle or word character fails to close and renders literal
   `**`. Authors MUST use GFM-safe `<strong>...</strong>` HTML tags (or restructure the sentence
   so punctuation does not sit between `**` and a Korean particle).

## Development Workflow & Quality Gates

1. **Research Gate**: Gather and cite official documentation, guides, exemplary examples, or trends
   via research tools prior to proposing or editing curriculum artifacts.
2. **TDD & Verification Gate**: Classify each lab file as a **Short Procedural Script** or
   **Modular & Multi-Step Lab Code**, then execute either direct runtime output inspection or
   test-first multi-technique verification accordingly.
3. **Pedagogical Review Gate**: Verify English code identifiers, plain-Korean beginner comments,
   inline term explanations, and the absence of mocks, hardcoding, or test-bypass workarounds in
   lab code.
4. **Markdown GFM Gate**: Verify via automated lint/tests that `README.md` and `docs/*.md` contain
   0 unclosed or mis-indented fenced code blocks, 0 `*{3,}` multi-asterisk sequences, and 0
   `punctuation + ** + word` flanking delimiter failures before committing or pushing.
5. **Commit Gate**: Author Git commit messages in specific, detailed, and friendly Korean.

## Governance

This constitution supersedes all informal conventions in this repository. All specifications,
plans, tasks, and code reviews MUST verify compliance with these principles.

- **Amendments & Deviations**: Amendments MUST be documented with rationale and a semantic version
  bump. `NON-NEGOTIABLE` principles (II and III) permit no ad-hoc deviations beyond rules
  explicitly codified within those principles; any justified deviation from other rules MUST be
  explicitly recorded in `plan.md` (`Constitution Check` / `Complexity Tracking`).
- **Versioning Policy**: Follows Semantic Versioning (`MAJOR.MINOR.PATCH`):
  - `MAJOR`: Backward-incompatible removals or redefinitions of core principles.
  - `MINOR`: Addition of new principles/sections or material expansion of governance rules.
  - `PATCH`: Clarifications, wording improvements, or non-semantic refinements.
- **Compliance Review**: Every specification, implementation plan, and pull request MUST confirm
  adherence to pedagogical clarity, research-backed decisions, authentic execution, TDD gates,
  GFM Korean Markdown rendering standards, and language standards.

**Version**: 1.2.0 | **Ratified**: 2026-12-01 | **Last Amended**: 2026-12-02
