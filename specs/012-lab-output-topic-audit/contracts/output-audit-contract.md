# Contract: Lab Output Audit & Pedagogical Signal Verification

**Feature**: `012-lab-output-topic-audit` | **Date**: 2026-12-03

## 1. Per-Step Audit Contract

Every lab `11`–`64` MUST be executed against real local inputs/datasets and evaluated on 4 criteria:

1. **Topic Visibility**: The actual stdout / generated file / rendered Streamlit UI explicitly demonstrates every objective in its `docs/*.md` `## 학습 목표`.
2. **Doc Consistency**: Every claim in `docs/*.md` (e.g., page/source citations, metadata display, refusal behavior, warning notes) matches actual runtime output.
3. **Warning Hygiene**: No confusing `DeprecationWarning` or `RapidOCR is missing` warnings appear during normal execution, and any relevant learner guidance is noted in `docs/*.md`.
4. **Beginner Readability**: Numeric outputs, metadata, and comparisons include clear Korean labels rather than raw unlabelled dumps.

## 2. Automated Output Verification Contract (`tests/test_lab_outputs.py`)

- **Streamlit AppTest Coverage**: All 10 Streamlit apps (`31`, `32`, `33`, `34`, `42`, `44`, `52`, `54`, `63`, `64`) MUST boot cleanly under `AppTest.from_file(...)` without uncaught exceptions and expose their expected UI controls and pedagogical output signals.
- **CLI Output Signal Coverage**: Non-LLM deterministic CLI labs (`12`, `13`, `14`, `15`, `41`, `43`, `51`, `61`, `62`) and comparison/warning checks MUST verify key output signals and zero `DeprecationWarning` / `RapidOCR` noise.
