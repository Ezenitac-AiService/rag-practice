# Implementation Plan: Lesson Introduction Mermaid Diagrams

**Branch**: `009-docs-intro-mermaid` | **Date**: 2026-12-03 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/spec.md)  
**Input**: Feature specification from `/specs/009-docs-intro-mermaid/spec.md`

## Summary

Add a clear, beginner-friendly Korean Mermaid diagram at the top introduction of all 25 instructional Markdown files in `docs/` (`00_설치와_환경점검.md` and `11_*` through `64_*`), positioned immediately after the H1 title and top metadata lines and directly before the first `##` heading, while preserving all existing `## 개념 설명` ASCII ```` ```text ```` blocks untouched. Follow TDD-first verification by extending [tests/test_markdown_gfm.py](file:///home/silverwoods/DEV/CODE/python/27_RAG/tests/test_markdown_gfm.py) with deterministic offline Mermaid placement, header, quoting, and syntax checks before editing the 25 lesson files.

## Technical Context

**Language/Version**: Markdown (GFM / Mermaid.js) + Python 3.12 (`uv` environment)  
**Primary Dependencies**: `pytest` (existing dev dependency in `pyproject.toml`) for automated GFM/Mermaid lint tests; GitHub Web UI / Mermaid.js for rendering  
**Storage**: Local filesystem (`docs/*.md`, `tests/test_markdown_gfm.py`)  
**Testing**: `uv run pytest tests/test_markdown_gfm.py -v` and full `uv run pytest -v` (currently 51 tests)  
**Target Platform**: GitHub Markdown web UI and standard Mermaid-enabled Markdown viewers (VS Code, Antigravity preview)  
**Project Type**: Educational curriculum repository (25 Markdown lesson guides + 24 Python lab scripts)  
**Performance Goals**: Offline test suite executes in `< 1s` for all 25+ Markdown files; each diagram remains scannable at `4–10` nodes  
**Constraints**: Must comply with Constitution `v1.2.0` (non-CS-major Korean clarity, evidence-based Mermaid syntax, zero unclosed fences, zero HTML tags inside Mermaid, zero regressions to existing `## 개념 설명` ASCII diagrams)  
**Scale/Scope**: 25 Markdown files in `docs/` (`00` + `11`–`64`), 1 test module (`tests/test_markdown_gfm.py`)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Target Audience & Pedagogical Clarity**: PASS — Every diagram uses plain, beginner-accessible Korean labels (`4–10` nodes) explaining inputs, processing, and outputs without assuming prior CS theory.
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — GitHub Mermaid support (`docs.github.com`) and Mermaid flowchart quoting/escaping rules (`mermaid.js.org` / Mermaid docs) were researched and documented in [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/research.md); each lesson diagram is verified against its actual `docs/*.md` content and lab script (`11_*.py`–`64_*.py`).
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — Tests validate real `docs/*.md` files on disk with deterministic structural/syntax rules (no mocked or hardcoded pass logic).
- **IV. Pragmatic Test-Driven Development (TDD)**: PASS — Automated Mermaid placement and syntax validation tests will be added to `tests/test_markdown_gfm.py` and verified to fail (Red) on the unmodified `docs/*.md` files before adding the 25 diagrams (Green).
- **V. Multilingual & Pedagogical Code Standards + Markdown GFM Gate**: PASS — Test code uses English identifiers with Korean comments/messages; `docs/*.md` use Korean with 0 GFM/CommonMark rendering regressions.

*Post-Phase 1 Re-Check*: All gates remain PASS with no complexity violations.

## Project Structure

### Documentation (this feature)

```text
specs/009-docs-intro-mermaid/
├── plan.md                                  # This file (/speckit-plan output)
├── research.md                              # Phase 0 research (GitHub Mermaid & escaping rules)
├── data-model.md                            # Phase 1 entities & 25-lesson diagram mapping
├── quickstart.md                            # Phase 1 validation guide
└── contracts/
    └── mermaid-diagram-contract.md          # Phase 1 placement & syntax contract
```

### Source Code (repository root)

```text
docs/
├── 00_설치와_환경점검.md                    # + intro Mermaid (setup & fallback overview)
├── 11_환경설정과_LLM단독호출.md             # + intro Mermaid (Category 10: Core Basics)
├── ... (12–63)
└── 64_음성지원_통합_RAG_챗봇.md             # + intro Mermaid (Category 60: Capstone)

tests/
└── test_markdown_gfm.py                     # Extended with intro Mermaid placement & syntax checks
```

**Structure Decision**: Modify only `tests/test_markdown_gfm.py` (to enforce the contract via TDD) and the 25 existing `docs/*.md` files (to insert the standalone top-level introduction Mermaid block). No Python lab scripts or `rag_helpers/` modules require changes.

## Complexity Tracking

No Constitution violations or extra architectural complexity introduced.
