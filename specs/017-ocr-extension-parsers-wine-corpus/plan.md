# Implementation Plan: Step 25 OCR Practice, Per-Extension CLI Parsers & Rich Pre-Collected Wine Corpus

**Branch**: `017-ocr-extension-parsers-wine-corpus` | **Date**: 2026-12-03 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/spec.md)  
**Input**: Feature specification from `/specs/017-ocr-extension-parsers-wine-corpus/spec.md`

## Summary

Deliver three curriculum enhancements across Stages 2x, 4x, and 5x:
1. **Step 25 OCR Practice (`US1`)**: Add `rapidocr-onnxruntime` to `pyproject.toml`, create `25_ocr_pdf_base.py` (+ `docs/25_OCR_스캔문서_텍스트추출.md`) demonstrating real local OCR extraction on a rendered/scanned PDF page and image fixture (contrasting `use_ocr=False` empty text vs. OCR-extracted text).
2. **Stage 4x Per-Extension Non-Streamlit CLI Parsers (`US2`)**: Rename `44_multiformat_rag_chatbot.py` → `48_multiformat_rag_chatbot.py` (`docs/44_...` → `docs/48_...`), replace combined `43_multiformat_parser_base.py` with 5 focused CLI steps—`43_txt_md_parser_base.py` (`.txt`/`.md`), `44_html_parser_base.py` (`.html`), `45_pptx_parser_base.py` (`.pptx`/`.ppt` guidance), `46_xlsx_parser_base.py` (`.xlsx`), `47_pdf_parser_base.py` (`.pdf`)—with 5 companion `docs/*.md` guides.
3. **Stage 5x Expanded Pre-Collected Wine Corpus (`US3`)**: Expand `DEFAULT_WINE_TOPICS` in `rag_helpers/wine_wiki.py` and refresh `data/wine_wiki_articles.json` via the Wikimedia MediaWiki API to `35`–`45` wine articles (grape varieties, major regions, winemaking, tasting, and pairing), plus document external dedicated wine-wiki feasibility in `research.md`.

## Technical Context

**Language/Version**: Python 3.12 (`uv` environment)  
**Primary Dependencies**: `rapidocr-onnxruntime` (added to `pyproject.toml`), `pymupdf`, `beautifulsoup4`, `python-pptx`, `openpyxl`, `requests`, `pytest>=9.2.0`  
**Storage**: `data/wine_wiki_articles.json` (`35`–`45` pre-collected wine articles)  
**Testing**: `uv run python -W error -m py_compile [1-6][0-9]_*.py rag_helpers/*.py`, `<= 79`-char comment check, `uv run pytest -m "not live_llm" -v`  
**Target Platform**: Linux and Windows 10 (`uv` Python 3.12, CPU-only offline execution)  
**Project Type**: Educational RAG curriculum scripts, docs, and corpus  
**Performance Goals**: `data/wine_wiki_articles.json` loads in `< 2s`; Step 25 OCR + Stage 4x CLI scripts run cleanly offline  
**Constraints**: Must comply with Constitution `v1.2.0` (real local OCR without mocks, `<= 79`-char plain-Korean comments, GFM + intro Mermaid diagrams in all `docs/*.md`)  
**Scale/Scope**: `pyproject.toml`, `25_ocr_pdf_base.py`, `43`–`48` scripts & docs, `rag_helpers/wine_wiki.py`, `data/wine_wiki_articles.json`, `README.md`, `tests/`

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — Separates OCR from native PDF extraction (`25`), isolates each file format (`43`–`47`), and pre-bundles wine articles (`51`+) with `<= 79`-char plain-Korean comments.
- **II. Evidence-Based Decisions (NON-NEGOTIABLE)**: PASS — OCR dependency check and external wine-wiki research documented in [research.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/017-ocr-extension-parsers-wine-corpus/research.md).
- **III. Authentic Implementation (NON-NEGOTIABLE)**: PASS — Uses real `RapidOCR`, real `pymupdf`/`BeautifulSoup`/`python-pptx`/`openpyxl`, and real Wikimedia MediaWiki API corpus.
- **IV. Pragmatic Test-Driven Development (TDD)**: PASS — Automated CLI, GFM, wine-corpus count, and cross-lingual retrieval tests verify every component.
- **V. Multilingual & Pedagogical Code Standards**: PASS — English identifiers, `<= 79`-char Korean comments, GFM-compliant docs with intro Mermaid diagrams.

*Post-Phase 1 Re-Check*: All gates remain PASS.

## Project Structure

```text
pyproject.toml                                # Add rapidocr-onnxruntime dependency
25_ocr_pdf_base.py                            # NEW: Step 25 real local OCR extraction practice
43_txt_md_parser_base.py                      # NEW: .txt/.md CLI parser base (replaces combined 43)
44_html_parser_base.py                        # NEW: .html CLI parser base
45_pptx_parser_base.py                        # NEW: .pptx/.ppt CLI parser base
46_xlsx_parser_base.py                        # NEW: .xlsx CLI parser base
47_pdf_parser_base.py                         # NEW: .pdf CLI parser base
48_multiformat_rag_chatbot.py                 # RENAMED from 44_multiformat_rag_chatbot.py
rag_helpers/wine_wiki.py                      # Expand DEFAULT_WINE_TOPICS (35-45 wine topics)
data/wine_wiki_articles.json                  # Expanded 35-45 pre-collected wine articles
README.md                                     # Update 25, 43-48 roadmap & lesson count
docs/24_현대적_마크다운_PDF_RAG.md             # Point next lesson to 25_OCR_스캔문서_텍스트추출.md
docs/25_OCR_스캔문서_텍스트추출.md              # NEW: Step 25 OCR guide
docs/42_카테고리_영구_RAG_챗봇.md             # Point next lesson to 43_텍스트_마크다운_파싱기초.md
docs/43_텍스트_마크다운_파싱기초.md            # NEW (replaces old combined docs/43)
docs/44_HTML_웹문서_파싱기초.md               # NEW
docs/45_PPT_PPTX_발표자료_파싱기초.md          # NEW
docs/46_엑셀_XLSX_표파싱기초.md                # NEW
docs/47_PDF_문서_파싱기초.md                  # NEW
docs/48_다중포맷_카테고리_RAG_챗봇.md          # RENAMED from docs/44_다중포맷_카테고리_RAG_챗봇.md
docs/51_영문위키_교차언어_기초.md             # Update [r1] link to 48_다중포맷_카테고리_RAG_챗봇.md
64_voice_rag_chatbot.py                       # Update 44->48 comment pointer
tests/test_lab_outputs.py                     # Test 25, 43-47 CLI & 48 Streamlit
tests/test_markdown_gfm.py                    # Update DOC_FILES expected count (28 -> 33)
tests/test_wine_wiki.py / test_rag_grounding.py # Verify >= 35 wine articles & cross-lingual retrieval
```

## Complexity Tracking

No Constitution violations or extra architectural complexity introduced.
