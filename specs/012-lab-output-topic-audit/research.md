# Research: Lab Actual Output vs. Lesson Topic Audit & Alignment

**Feature**: `012-lab-output-topic-audit` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/spec.md)

## Research Summary

### 1. Execution & Observation Strategy Across All 24 Labs

- **CLI Labs (14 scripts)**: `11`, `12`, `13`, `14`, `15`, `21`, `22`, `23`, `41`, `43`, `51`, `53`, `61`, `62`.
  - **Interactive `input()` scripts** (`22`, `43`, `51`, `53`, `61`): Driven via deterministic `stdin` lines (e.g., sample question + `q` for `22`, default Enter for `43`/`51`/`53`/`61`) so every script runs to exit code `0` and produces full observed output.
- **Streamlit Web Labs (10 scripts)**: `31`, `32`, `33`, `34`, `42`, `44`, `52`, `54`, `63`, `64`.
  - **Decision**: Drive all 10 apps via `streamlit.testing.v1.AppTest` (confirmed available on installed `streamlit 1.67.0`) to execute the real app script, submit real chat inputs / sidebar selections / file or image uploads / TTS toggles, and assert rendered markdown, `**참고 출처:**`, refusal notices, and `st.audio` widgets; supplement with a live browser spot-check on representative integrated apps (e.g., `64`).
  - **Rationale**: `AppTest` runs the authentic Streamlit script in-process without mocking LLM/vector-store logic while capturing every rendered widget and warning deterministically.

### 2. Third-Party Warning Audit (`DeprecationWarning` / `RapidOCR`)

- **Decision**: Inspect `stderr` and `warnings` across all 24 lab runs. Any `langchain_community` `DeprecationWarning` (detected in `12`, `15`, `21`, `22`, `34`) or `RapidOCR` warning will be logged as an Output Gap, remediated where safe/clean without breaking lab behavior (e.g., replacing `PyMuPDFLoader` with direct `pymupdf` extraction in `12`/`22`, or handling `FAISS` cleanly), and documented with a concise learner note in the corresponding `docs/*.md` guide per clarification.
- **Rationale**: Trainees on Windows 10 and Ubuntu should not be distracted by sunset/OCR warnings while learning core RAG concepts.

### 3. Audit Artifact & Repeatable Verification

- **Decision**: Record all 24 per-step audit findings (observed output evidence, `Aligned` vs `Gap Found`, remediation applied, post-fix verification) in `specs/012-lab-output-topic-audit/audit-report.md`, and encode repeatable output-signal regression checks (for both CLI output contracts and Streamlit `AppTest` UI contracts) in `tests/test_lab_outputs.py`.
- **Rationale**: Keeps audit evidence transparent and prevents future edits from silently dropping pedagogical output signals.
