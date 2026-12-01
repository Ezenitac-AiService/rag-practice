# Contract: Curriculum Lesson Scripts & CLI Behavior

**Feature**: `001-step-by-step-rag-curriculum` | **Date**: 2026-12-01

## Lesson File Sequence & Responsibilities

| File | Concept | External API Required? | Input Data | Observable Output |
| --- | --- | --- | --- | --- |
| `01_settings_and_llm.py` | Setup & Baseline LLM ("Why RAG?") | Optional (2-way) | `.env`, sample private question | Env check pass/fail; LLM gap demo (or friendly setup guide) |
| `02_chunking.py` | Document Loading & Chunking | No (Local) | `전자정부웹사이트UIUX가이드라인.pdf` (or sample text) | Loaded page count, chunk count, sample chunk previews & overlap |
| `03_embedding.py` | Text-to-Vector Embedding | No (Local) | Short Korean/English sentences | Vector dimension (`1024`), first N values, L2 norm |
| `04_similarity.py` | Semantic Similarity Search | No (Local) | 1 query + 4–5 candidate sentences | Ranked similarity scores (`0.0`–`1.0`) showing synonym match |
| `05_vector_db.py` | Vector DB Storage & Top-k Retrieval | No (Local) | `car_prices.xlsx` | Fresh `FAISS` index creation, saved path, top-k retrieved rows |
| `06_tabular_rag.py` | Structured Data RAG (Capstone 1) | 2-way LLM | `car_prices.xlsx` + preset queries | Grounded answers + at least 1 out-of-scope refusal |
| `07_pdf_rag.py` | Interactive Baseline PDF RAG (Capstone 2) | 2-way LLM | `전자정부웹사이트UIUX가이드라인.pdf` | Fresh `Chroma` DB creation, sample + interactive Q&A (`q` to quit) + out-of-scope refusal |
| `08_modern_pdf_rag.py` | Modern PDF RAG Upgrade (Capstone 3) | 2-way LLM | `전자정부웹사이트UIUX가이드라인.pdf` | `pymupdf4llm` Markdown + `MarkdownHeaderTextSplitter` comparison + grounded Q&A & refusal |

## Required Pedagogical & Error-Handling Invariants

1. Every script MUST print a clear Korean header showing:
   - `[이전 단계]` (what was learned previously)
   - `[이번 단계]` (current learning goal)
   - `[다음 단계]` (why the next lesson is needed)
2. Missing or empty source files (`car_prices.xlsx`, PDF) MUST exit cleanly with a clear Korean
   error message rather than an unhandled traceback.
3. All code syntax/identifiers MUST be English; comments MUST be specific, friendly, beginner-accessible
   Korean explaining *why* and defining unavoidable technical terms inline.
