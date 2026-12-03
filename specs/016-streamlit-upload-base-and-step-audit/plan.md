# Implementation Plan: Streamlit File-Upload Base Step & Curriculum Steep-Jump Subdivision Audit

**Branch**: `016-streamlit-upload-base-and-step-audit` | **Date**: 2026-12-03 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/spec.md)  
**Input**: Feature specification from `/specs/016-streamlit-upload-base-and-step-audit/spec.md`

## Summary

Subdivide the two confirmed steep-jump transitions in the curriculum (`22`→`23` and `33`→`34`), reassign sequential numbering cleanly, and align all docs, comments, `README.md`, and automated tests:
1. **Stage 2x Subdivision**:
   - Create `23_markdown_pdf_base.py` (+ `docs/23_마크다운_PDF_변환기초.md`): standalone CLI base step demonstrating `pymupdf4llm.to_markdown()` + `split_markdown_with_headers()` chunk inspection without Chroma or LLM calls.
   - Move `23_modern_pdf_rag.py` → `24_modern_pdf_rag.py` and `docs/23_현대적_마크다운_PDF_RAG.md` → `docs/24_현대적_마크다운_PDF_RAG.md`.
2. **Stage 3x Subdivision**:
   - Create `34_streamlit_file_upload_base.py` (+ `docs/34_Streamlit_파일업로드_저장기초.md`): standalone Streamlit base app demonstrating `st.file_uploader`, metadata inspection (filename, byte size, MIME type), sanitized byte saving (`Path(name).name`) to `outputs/stage34_uploads/`, saved-file listing, and folder reset—without chunking, embeddings, vector stores, or LLMs.
   - Move `34_web_doc_upload_rag.py` → `35_web_doc_upload_rag.py` and `docs/34_세션_문서업로드_RAG.md` → `docs/35_세션_문서업로드_RAG.md`.
3. **Cross-Curriculum Audit & Alignment**:
   - Update all stage/filename pointers in `README.md`, `docs/*.md`, `33_streamlit_rag_chatbot.py`, `42_category_rag_chatbot.py`, and `tests/test_lab_outputs.py` / `tests/test_markdown_gfm.py` (`28` docs total: `00` + `26` lessons + `RAG_품질검증_및_카세트_운영가이드.md`).
   - Enforce `<= 79`-character Korean `#` comments on newly created scripts (`015` standard).

## Technical Context

**Language/Version**: Python 3.12 (`uv` environment)  
**Primary Dependencies**: `streamlit>=1.40.0`, `pymupdf4llm`, `rag_helpers/rag_utils.py`, `pytest>=9.2.0`  
**Storage**: `outputs/stage34_uploads/` (gitignored practice directory for `34_streamlit_file_upload_base.py`)  
**Testing**: `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py` and `uv run pytest -m "not live_llm" -v`  
**Target Platform**: Linux and Windows 10 (`uv` Python 3.12)  
**Project Type**: Educational RAG curriculum & Streamlit web app  
**Performance Goals**: `23_markdown_pdf_base.py` and `34_streamlit_file_upload_base.py` run in `< 10s` without LLM/embedding setup  
**Constraints**: Must comply with Constitution `v1.2.0` (authentic behavior without mocks, `<= 79`-char plain-Korean comments on new concepts, GFM + intro Mermaid diagram in every `docs/*.md`)  
**Scale/Scope**: 26 numbered lesson scripts (`11`–`64`), 28 `docs/*.md` files, `README.md`, `tests/test_lab_outputs.py`, `tests/test_markdown_gfm.py`

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — Removes the two steepest difficulty cliffs (`22`→`23` and `33`→`34`) with dedicated `Base` steps and plain-Korean explanations.
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — Grounded in full `11`–`64` transition audit ([research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/016-streamlit-upload-base-and-step-audit/research.md)).
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — Real `pymupdf4llm` PDF->Markdown conversion and real `st.file_uploader` -> `Path.write_bytes()` server storage.
- **IV. Pragmatic Test-Driven Development (TDD)**: PASS — Add `AppTest` + CLI output assertions in `tests/test_lab_outputs.py` and update `tests/test_markdown_gfm.py` before/alongside implementation.
- **V. Multilingual & Pedagogical Code Standards**: PASS — English identifiers, `<= 79`-char Korean comments, GFM-compliant docs with intro Mermaid diagrams.

*Post-Phase 1 Re-Check*: All gates remain PASS.

## Project Structure

### Source & Documentation Touchpoints

```text
23_markdown_pdf_base.py                      # NEW: PDF->Markdown & header-split base (no Chroma/LLM)
24_modern_pdf_rag.py                         # RENAMED from 23_modern_pdf_rag.py (stage markers updated)
34_streamlit_file_upload_base.py             # NEW: Streamlit file upload & server save base (outputs/stage34_uploads/)
35_web_doc_upload_rag.py                     # RENAMED from 34_web_doc_upload_rag.py (stage markers updated)
33_streamlit_rag_chatbot.py                  # Update 23/34 pointer comments & expander text
42_category_rag_chatbot.py                   # Update 34->35 pointer comments
README.md                                    # Update 23->24, 34->35 & add new 23, 34 entries (26 lessons total)
docs/22_기본_PDF_RAG.md                       # Point next lesson to 23_마크다운_PDF_변환기초.md
docs/23_마크다운_PDF_변환기초.md               # NEW: Lesson doc with intro Mermaid
docs/24_현대적_마크다운_PDF_RAG.md             # RENAMED from docs/23_현대적_마크다운_PDF_RAG.md
docs/31_Streamlit_웹UI_기초.md                # Update [r1] link to 24_현대적_마크다운_PDF_RAG.md
docs/33_Streamlit_PDF_RAG_챗봇.md            # Point next lesson to 34_Streamlit_파일업로드_저장기초.md
docs/34_Streamlit_파일업로드_저장기초.md       # NEW: Lesson doc with intro Mermaid
docs/35_세션_문서업로드_RAG.md                # RENAMED from docs/34_세션_문서업로드_RAG.md
docs/41_영구_카테고리_컬렉션_기초.md           # Update [r1] link to 35_세션_문서업로드_RAG.md
tests/test_lab_outputs.py                    # Update 23->24, 34->35 + add 23 & 34 tests
tests/test_markdown_gfm.py                   # Update DOC_FILES expected count (26 -> 28)
```

## Complexity Tracking

No Constitution violations or extra architectural complexity introduced.
