# Implementation Plan: Lab Actual Output vs. Lesson Topic Audit & Alignment

**Branch**: `012-lab-output-topic-audit` | **Date**: 2026-12-03 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/spec.md)  
**Input**: Feature specification from `/specs/012-lab-output-topic-audit/spec.md`

## Summary

Execute and audit the **actual runtime outputs** of all `24` curriculum labs (`11`–`64`)—running all `14` CLI scripts with deterministic inputs and driving all `10` Streamlit web apps via `streamlit.testing.v1.AppTest` (plus a live browser spot-check on representative apps)—to verify that every lab's real output visibly demonstrates its `docs/*.md` learning objectives without confusing third-party warnings (`DeprecationWarning`, `RapidOCR is missing`). Record all `24` per-step verdicts and evidence in `audit-report.md`, remediate any discovered Output Gaps or Doc Alignment Gaps (adding learner warning/output guidance to `docs/*.md`), and lock in key output signals via `tests/test_lab_outputs.py`.

## Technical Context

**Language/Version**: Python 3.12 (`uv` environment)  
**Primary Dependencies**: `streamlit==1.67.0` (`AppTest`), `pymupdf>=2.2`, `pytest`, `rag_helpers/`  
**Storage**: Local filesystem (`docs/*.md`, `[1-6][0-9]_*.py`, `tests/test_lab_outputs.py`, `specs/012-lab-output-topic-audit/audit-report.md`)  
**Testing**: `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py && uv run pytest -v`  
**Target Platform**: Windows 10 (trainee lab PCs) and Ubuntu Linux  
**Project Type**: Educational RAG curriculum (`24` lab scripts + `25` Markdown guides + `tests/`)  
**Performance Goals**: Offline output-contract tests run deterministically; full 24-step audit executes against real local datasets and configured Groq/Ollama providers  
**Constraints**: Must comply with Constitution `v1.2.0` (Principle II evidence-based audit, Principle III authentic execution without mocks, Principle IV TDD for new output tests, Principle V Korean beginner comments & `Markdown GFM Gate`)  
**Scale/Scope**: `24` lab scripts (`14` CLI + `10` Streamlit), matching `docs/*.md` files, `audit-report.md`, and `tests/test_lab_outputs.py`

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Target Audience & Pedagogical Clarity**: PASS — Ensures every lab's actual output communicates its topic clearly to non-CS beginners.
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — Every `Aligned` / `Gap Found` verdict is backed by verbatim captured execution output, never guessed.
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — Audits real script runs and real `AppTest` UI renders using local datasets and real Groq/Ollama calls.
- **IV. Pragmatic Test-Driven Development (TDD)**: PASS — Any code remediation and `tests/test_lab_outputs.py` output-contract assertions follow test-first verification.
- **V. Multilingual & Pedagogical Code Standards + Markdown GFM Gate**: PASS — English code/Korean beginner comments; all updated `docs/*.md` verified by `tests/test_markdown_gfm.py`.

*Post-Phase 1 Re-Check*: All gates remain PASS.

## Project Structure

### Documentation (this feature)

```text
specs/012-lab-output-topic-audit/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── audit-report.md                         # Generated during implementation: 24-step evidence & verdicts
└── contracts/
    └── output-audit-contract.md
```

### Source Code (repository root)

```text
[1-6][0-9]_*.py                             # 24 audited lab scripts (only Gap Found scripts modified)
docs/[1-6][0-9]_*.md                        # Corresponding guides (updated for Doc Alignment / warning notes)
tests/
├── test_lab_outputs.py                     # New repeatable CLI & Streamlit AppTest output-signal checks
└── test_markdown_gfm.py                    # Existing GFM + Mermaid gate
```

**Structure Decision**: Keep `audit-report.md` inside `specs/012-lab-output-topic-audit/` for traceability, add repeatable output-signal tests in `tests/test_lab_outputs.py`, and touch only those `[1-6][0-9]_*.py` and `docs/*.md` files where actual execution reveals a pedagogical or warning gap.

## Complexity Tracking

No Constitution violations or extra architectural complexity introduced.
