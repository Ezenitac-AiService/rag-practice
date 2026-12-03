# Quickstart Validation Guide: Lab Actual Output vs. Lesson Topic Audit & Alignment

**Feature**: `012-lab-output-topic-audit` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/spec.md) | **Contract**: [output-audit-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/contracts/output-audit-contract.md)

## Validation Steps

### 1. Review 24-Step Audit Report

Inspect [audit-report.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/audit-report.md) to confirm all `24/24` labs (`11`–`64`) have captured real execution evidence and `0` unresolved gaps.

### 2. Run Automated Output-Contract & Full Test Suite

```bash
uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py && uv run pytest -v
```

**Expected Outcome**:
- Zero compile errors/warnings across all `24` lab scripts and `rag_helpers/`.
- All existing tests (`56`) plus new `tests/test_lab_outputs.py` checks pass with `0` failures.

### 3. Live Browser Spot-Check (Representative Streamlit Capstone)

Run `uv run streamlit run 64_voice_rag_chatbot.py` and verify dual-mode RAG/Sommelier switching, `**참고 출처:**`, and `st.audio` rendering in a browser.
