# Research: Lesson Introduction Mermaid Diagrams

**Feature**: `009-docs-intro-mermaid` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/spec.md)

## Research Summary

### 1. GitHub Mermaid Rendering Support & Diagram Types

- **Decision**: Use standard top-level fenced ` ```mermaid ... ``` ` blocks (0-space indentation) with `flowchart LR`, `flowchart TD`, and `sequenceDiagram` only.
- **Rationale**: GitHub officially renders `mermaid` fenced code blocks using Mermaid.js (`docs.github.com`). `flowchart LR` (horizontal pipeline), `flowchart TD` (branching/top-down architecture), and `sequenceDiagram` (turn-based user/app/LLM interaction) are universally supported across GitHub web UI, VS Code, and Antigravity Markdown previewers, and match the pedagogical needs of sequential RAG pipelines and interactive chatbots.
- **Alternatives considered**:
  - `timeline` or `mindmap`: Less effective at showing data flow (`input -> transform -> output`) and conditional fallback branches (`Groq -> fallback -> Ollama`).
  - Nested or indented Mermaid fences inside lists: Rejected per Constitution `v1.2.0` GFM Rule 1; top-level placement before the first `##` heading avoids list-indentation issues completely.

### 2. Korean Labels & Special Character Escaping in Mermaid

- **Decision**: Enclose every node label in double quotes (`NodeId["라벨 (설명)"]`) and every edge label with spaces or punctuation in double quotes (`A -->|"조건 (예: 429)"| B`), avoid HTML tags (`<br/>`, `<b>`) inside labels, and represent literal inner double quotes with `#quot;` (or avoid inner quotes altogether).
- **Rationale**: Per Mermaid flowchart syntax documentation, unquoted parentheses `()`, brackets `[]`, braces `{}`, slashes `/`, colons `:`, or ampersands `&` inside node definitions are interpreted as node-shape delimiters or syntax tokens, causing GitHub Mermaid parse errors. Quoting every node label (`["..."]`, `{"..."}`, `(["..."])`) eliminates delimiter collisions cleanly while preserving natural Korean explanations with parentheses. Avoiding raw HTML tags ensures strict compatibility across renderers and matches project Mermaid safety guidelines.
- **Alternatives considered**:
  - Unquoted labels without parentheses: Rejected because non-CS beginners benefit from inline parenthetical explanations (e.g., `"임베딩 (숫자 벡터)"`).
  - Backslash escaping `\"` inside labels: Rejected because Mermaid versions vary on backslash escaping, whereas `#quot;` (or single quotes/plain text) is consistently supported.

### 3. Placement & Coexistence with Existing `## 개념 설명` ASCII Diagrams

- **Decision**: Insert exactly one standalone ` ```mermaid ... ``` ` block immediately after the H1 title (`# ...`) and any top-level metadata lines (`실습 파일: ...`, `사용 자료: ...`, `저장 경로: ...`, `출력 파일: ...`), and immediately before the first `##` heading (`## 앞 단계에서 이어받는 것` for `11`–`64`, `## 학습 목표` for `00`), with no extra wrapper subheading or caption. Keep all existing ```` ```text ```` blocks under `## 개념 설명` untouched.
- **Rationale**: Confirmed during `/speckit-clarify` (`Session 2026-12-03`). All 25 `docs/*.md` files follow this exact top-level header structure, making placement deterministic, visually prominent on first open, and safe against regressions in existing sections.
- **Alternatives considered**:
  - Adding a `## 한눈에 보는 실습 흐름` subheading: Rejected in clarification to keep the first screen compact and preserve existing section order.
  - Deleting existing ```` ```text ```` blocks: Rejected in clarification to preserve inline text-mode reference.

### 4. Offline Automated Verification Strategy

- **Decision**: Extend `tests/test_markdown_gfm.py` (or add a dedicated test module alongside it) to validate all 25 `docs/*.md` files offline for:
  1. Exact count & placement: exactly 1 `mermaid` block positioned before the first `##` heading (after `#` and metadata lines).
  2. Supported diagram header (`flowchart LR`, `flowchart TD`, `sequenceDiagram`).
  3. Node count guideline (concise 4–10 nodes/participants) and non-empty Korean content.
  4. Syntax safety: properly closed ` ``` ` fence, zero raw HTML tags (`<...>`), zero unquoted node labels containing `(` or `)` or `/`, and zero unescaped inner quotes.
  5. Continued 100% pass of existing GFM Korean rendering rules (`list-scoped fence indentation`, `*{3,}`, `punctuation + ** + word`).
- **Rationale**: Offline structural + syntax-lint pytest checks run deterministically in `<1s` without requiring network access or headless browsers, adhering to Constitution Principle III (no mocked/fake behavior) and Principle IV (TDD-first: write failing Mermaid validation tests before editing `docs/*.md`).
- **Alternatives considered**:
  - Requiring headless Chromium + Mermaid CLI (`mmdc`) in CI: Rejected because Node/Chromium is not part of the Python `uv` environment (`pyproject.toml`) and adds unnecessary environment coupling, though optional spot-check rendering via GitHub/preview remains supported.
