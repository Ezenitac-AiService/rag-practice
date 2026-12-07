# Research: Step 25 Scanned PDF Generation & OCR Verification Enhancements (`021-step25-ocr-improvements`)

## 1. Evaluation of Uncommitted `25_ocr_pdf_base.py` Changes

- **Decision**: Adopt the improved `25_ocr_pdf_base.py` generation and verification checks, change `OUTPUT_PDF_PATH` from `Path("scanned_sample.pdf")` to `Path("outputs/scanned_sample.pdf")` with `OUTPUT_PDF_PATH.parent.mkdir(parents=True, exist_ok=True)`, remove the untracked root `scanned_sample.pdf`, and synchronize `docs/25_OCR_스캔문서_텍스트추출.md` and `tests/test_lab_outputs.py`.
- **Rationale**:
  - Verified directly: `uv run python 25_ocr_pdf_base.py` exits `0`, produces `0` lines over `79` chars, extracts `"RAG OCR Practice: Cabernet Sauvignon 2026"` with confidence `0.9936` and `원본 텍스트 완전 일치 여부: True`.
  - `.gitignore` already ignores `outputs/` (`L27`), whereas writing to repo root `scanned_sample.pdf` leaves an untracked binary file in `git status` on every run.
  - Keeping Step 25 focused on *generating* a simulated scanned PDF into `outputs/` and verifying image objects / confidence / exact match complements Step 48 (`48_ocr_pdf_parser_base.py`), which *reads* a pre-saved multi-page scanned PDF from `data/samples/sample_scanned.pdf`.
- **Alternatives Considered**:
  - Adding `scanned_sample.pdf` to `.gitignore` or committing it at root: rejected because `outputs/` already exists as the repository's git-ignored generated-artifact folder.
