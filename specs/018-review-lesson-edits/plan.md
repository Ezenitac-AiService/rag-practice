# Implementation Plan: Curriculum Lesson Edit Triage and Disposition

**Branch**: `018-review-lesson-edits` | **Date**: 2026-12-04 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/018-review-lesson-edits/spec.md`

## Summary

Audit all uncommitted workspace changes after live classroom instruction, separate the 2 modified curriculum files (`35_web_doc_upload_rag.py`, `41_category_store_base.py`) from 20 out-of-scope Spec Kit tooling files, classify each lesson change hunk as Intentional Improvement, Unintended Change, or Mistake, and—upon maintainer approval—apply `Keep with Correction` and `Revert` dispositions alongside synchronized updates to `docs/41_영구_카테고리_컬렉션_기초.md` and `tests/test_lab_outputs.py`.

## Technical Context

**Language/Version**: Python 3.12 (`uv` environment), GitHub Flavored Markdown (`docs/*.md`)
**Primary Dependencies**: `langchain-chroma`, `langchain-huggingface`, `langchain-community` (FAISS), `streamlit`, `pytest`
**Storage**: Local Chroma persistence (`./chroma_db_category_base`), in-memory FAISS (`st.session_state`)
**Testing**: `pytest -m "not live_llm"`, `tests/test_lab_outputs.py`, `tests/test_markdown_gfm.py`, `py_compile -W error`
**Target Platform**: Linux classroom/instructor environment (`BAAI/bge-m3` local CPU embeddings)
**Project Type**: Vocational RAG curriculum repository (numbered lab scripts + Markdown guides + pytest suite)
**Performance Goals**: Offline verification suite completes without timeouts; `41_category_store_base.py` executes within 90s
**Constraints**: Projector readability (`<= 79` chars/line), beginner-friendly Korean `#` comments, English code identifiers, GFM compliance, non-lesson files untouched (`FR-008`), maintainer approval gate before applying edits (`FR-006`)
**Scale/Scope**: 2 modified lesson scripts (`35_web_doc_upload_rag.py`, `41_category_store_base.py`), 1 companion guide (`docs/41_영구_카테고리_컬렉션_기초.md`), 1 test file (`tests/test_lab_outputs.py`), 20 out-of-scope tooling files excluded

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Target Audience & Pedagogical Clarity**: PASS — Triage preserves multi-document/multi-chunk and stage-number clarity improvements while reverting collapsed docstrings and fixing `<= 79`-char projector readability.
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — Every hunk disposition in `research.md` and `data-model.md` is grounded in actual `git diff`, line-length checks, companion doc inspection, and `tests/test_lab_outputs.py` assertions.
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — `35_web_doc_upload_rag.py` and `41_category_store_base.py` use real `FAISS` and `Chroma` persistence with zero mocks.
- **IV. Pragmatic TDD**: PASS — Existing `tests/test_lab_outputs.py` and `tests/test_markdown_gfm.py` will be synchronized and executed after approved edits.
- **V. Multilingual & Pedagogical Code Standards**: PASS — Spec/plan artifacts in English; learner comments in plain Korean (`<= 79` chars); GFM rules verified via `test_markdown_gfm.py`.

*Post-Design Re-check*: PASS — No Constitution violations or Complexity Tracking deviations required.

## Project Structure

### Documentation (this feature)

```text
specs/018-review-lesson-edits/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output: workspace diff & hunk evidence
├── data-model.md        # Phase 1 output: file inventory & hunk triage matrix
└── quickstart.md        # Phase 1 output: post-triage validation commands
```

### Source Code (repository root)

```text
35_web_doc_upload_rag.py              # Stage 35 Streamlit session upload RAG (Keep with Correction)
41_category_store_base.py             # Stage 41 Chroma category base (Partial Revert + Keep with Correction)
docs/41_영구_카테고리_컬렉션_기초.md     # Companion guide synced to Stage 41 multi-doc/chunk flow
tests/test_lab_outputs.py             # Automated Stage 41 output assertions synced to kept output
```

**Structure Decision**: Direct surgical updates only to the 2 modified lesson scripts and the 2 synchronized companion artifacts (`docs/41_...md`, `tests/test_lab_outputs.py`), leaving all 20 `.agents/skills/` and `.specify/` files untouched per `FR-008`.

## Complexity Tracking

> No Constitution violations; table intentionally empty.
