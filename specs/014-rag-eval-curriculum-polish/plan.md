# Implementation Plan: Curriculum Self-Evaluation Integration, Numeric Formatting Clarity & Cassette Maintenance

**Branch**: `014-rag-eval-curriculum-polish` | **Date**: 2026-12-03 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/014-rag-eval-curriculum-polish/spec.md)  
**Input**: Feature specification from `/specs/014-rag-eval-curriculum-polish/spec.md`

## Summary

Integrate the three quality-report recommendations into the `27_RAG` curriculum without cluttering beginner pacing:
1. Add a collapsible (`st.expander`) **RAG Triad Self-Evaluation** panel inside `33_streamlit_rag_chatbot.py` powered by `rag_helpers/rag_eval.py` (`verify_groundedness` / `verify_out_of_scope_refusal`), supporting deterministic offline sample evaluation and optional evaluation of the latest live chat turn.
2. Add beginner-friendly Korean explanations on raw-vs-comma numeric formatting equivalence (`4086000` vs `4,086,000`) in `21_tabular_rag.py` and `docs/21_엑셀표_RAG.md`.
3. Add `docs/RAG_품질검증_및_카세트_운영가이드.md` documenting live end-to-end verification, secret-scrubbing checklists, and manual cassette refresh procedures for `tests/fixtures/rag_grounding_cassettes.json`, verified via Streamlit `AppTest` and GFM tests.

## Technical Context

**Language/Version**: Python 3.12 (`uv` environment)  
**Primary Dependencies**: `streamlit>=1.40.0`, `pytest>=9.2.0`, `rag_helpers/rag_eval.py`  
**Storage**: Existing `tests/fixtures/rag_grounding_cassettes.json` (read-only reference in docs)  
**Testing**: `uv run pytest tests/test_lab_outputs.py tests/test_markdown_gfm.py tests/test_rag_eval.py -v` and full `uv run pytest -m "not live_llm" -v`  
**Target Platform**: Linux and Windows 10 (`uv` Python 3.12)  
**Project Type**: Educational RAG curriculum & Streamlit web app polish  
**Performance Goals**: Offline self-evaluation check completes in `< 5s` (pure string/Triad check in `rag_eval.py`, `< 100ms`)  
**Constraints**: Must comply with Constitution `v1.2.0` (preserve beginner script simplicity, authentic `rag_eval` logic without mocks, English identifiers + beginner Korean comments, GFM/CommonMark-safe Korean Markdown)  
**Scale/Scope**: 4 touched/added curriculum & doc files (`33_streamlit_rag_chatbot.py`, `21_tabular_rag.py`, `docs/21_엑셀표_RAG.md`, `docs/RAG_품질검증_및_카세트_운영가이드.md`) + `tests/test_lab_outputs.py` / `tests/test_markdown_gfm.py` verification

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — Collapsible expander keeps `33_streamlit_rag_chatbot.py` clean while giving learners plain-Korean Triad diagnostics; `21_tabular_rag.py` and `docs/21_엑셀표_RAG.md` explain numeric comma formatting without CS jargon.
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — Grounded directly in empirical findings from Feature `013` live Groq vs `car_prices.xlsx` evaluation.
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — Self-evaluation panel calls real `rag_helpers.rag_eval.verify_groundedness` and `verify_out_of_scope_refusal` (no fake pass/fail stubs).
- **IV. Pragmatic Test-Driven Development (TDD)**: PASS — Streamlit `AppTest` cases in `tests/test_lab_outputs.py` and GFM checks in `tests/test_markdown_gfm.py` validate UI behavior and Markdown rendering.
- **V. Multilingual & Pedagogical Code Standards**: PASS — English code identifiers, Korean beginner comments, and GFM-compliant Korean documentation (`<strong>...</strong>` where needed for CommonMark punctuation boundaries).

*Post-Phase 1 Re-Check*: All gates remain PASS.

## Project Structure

### Documentation (this feature)

```text
specs/014-rag-eval-curriculum-polish/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/
    └── self-eval-ui-contract.md
```

### Source Code (repository root)

```text
21_tabular_rag.py                              # Add Korean comment explaining raw vs comma-formatted numbers
33_streamlit_rag_chatbot.py                    # Add collapsible RAG Triad self-evaluation expander panel
docs/
├── 21_엑셀표_RAG.md                            # Add learner note on 4086000 vs 4,086,000 numeric formatting
└── RAG_품질검증_및_카세트_운영가이드.md         # Step-by-step live verification & cassette refresh guide
tests/
├── test_lab_outputs.py                        # Add AppTest check for Step 33 self-evaluation expander
└── test_markdown_gfm.py                       # Automatically validates new/updated docs/*.md GFM rules
```

## Complexity Tracking

No Constitution violations or extra architectural complexity introduced.
