# Contract: Step 23 Console Comparison Output

**Feature**: `010-modern-pdf-table-comparison` | **Date**: 2026-12-03

## 1. Warning-Free Execution Contract

- Running `uv run python 23_modern_pdf_rag.py` MUST NOT emit `Warning: RapidOCR is missing`.
- Running `uv run python -W default 23_modern_pdf_rag.py` (or default Python invocation) MUST NOT emit `DeprecationWarning` from `langchain_community`.

## 2. Comparison Output Structure

Section `2)` of `23_modern_pdf_rag.py` MUST print:

1. **Chunk Count & Non-Empty Metadata Summary**:
   - Lesson 22 baseline chunk count + sample metadata (`source`, `page`, ...).
   - Lesson 23 structure chunk count + non-empty heading metadata from `select_sample_metadata_chunk(modern_chunks)` (indicating chunk index, e.g., `{'h2': ...}`).
2. **Same-Page Table Comparison Block**:
   - Displays the detected 1-based page number (e.g., `33페이지`, or fallback notice if no table exists).
   - `[22단계 방식 - 일반 텍스트]` metadata + bounded excerpt (`<= 10` lines, `<= 400` chars, `...` if truncated).
   - `[23단계 방식 - 마크다운 구조]` heading metadata + bounded excerpt (`<= 10` lines, `<= 400` chars, `...` if truncated) showing preserved `| ... |` table lines.
3. **Downstream Invariance**:
   - Sections `3)` (Chroma `./chroma_db_modern` indexing/connection) and `4)` (RAG Q&A + out-of-scope refusal) remain unchanged in behavior.
