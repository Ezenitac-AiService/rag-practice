# Implementation Plan: Step-by-Step RAG Curriculum

**Branch**: `001-step-by-step-rag-curriculum` | **Date**: 2026-12-01 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/001-step-by-step-rag-curriculum/spec.md)

**Input**: Feature specification from `/specs/001-step-by-step-rag-curriculum/spec.md`

## Summary

Reorganize the monolithic RAG starter curriculum (`01_settings.py`, `02_RAG.py`, `03_PDF_RAG.py`)
into an 8-lesson, cognitive-load-friendly progression for non-CS-major vocational trainees:
(1) Environment Setup & Baseline LLM, (2) Document Loading & Chunking, (3) Embedding,
(4) Similarity, (5) Vector Database, (6) Structured/Tabular Data RAG, (7) Interactive Baseline
PDF Q&A RAG, and (8) Modern-Trend PDF RAG Upgrade (`pymupdf4llm` structure-aware Markdown
parsing & `MarkdownHeaderTextSplitter` header-based chunking)—accompanied by a Korean `README.md`
roadmap and a `backup/` folder preserving original files and pre-built DB directories. Lessons 1,
6, 7, and 8 support a 2-way LLM setup (cloud Groq default with automatic fallback to local Ollama
`gemma4:e4b` on missing key or `429` rate limits), shown inline in Lesson 1 and extracted into a
test-first verified `rag_helpers/llm_provider.py` module for Lessons 6–8.

## Technical Context

**Language/Version**: Python 3.12 (`.python-version`, managed via `uv`)

**Primary Dependencies**: `langchain-huggingface`, `sentence-transformers` (`BAAI/bge-m3`),
`langchain-community`, `langchain-text-splitters`, `pymupdf`, `pymupdf4llm` (to add via `uv add`),
`faiss-cpu`, `langchain-chroma`, `langchain-groq`, `langchain-ollama` (to add via `uv add`),
`pandas`, `openpyxl`, `python-dotenv`, `numpy`

**Storage**: Local filesystem (`./faiss_car_prices/` for FAISS tabular index, `./chroma_db/` for
Chroma PDF collection, `backup/` for legacy files, `tests/fixtures/` for scrubbed recorded API
responses)

**Testing**: `pytest` (to add via `uv add --dev pytest`) for modular/shared helpers + recorded
real-response replay; direct script execution & output inspection for short procedural lessons
(`01`–`05`)

**Target Platform**: Standard Linux/Windows vocational training PCs (CPU-only for Lessons 2–5 and
embeddings; ~6–10 GB RAM when running local Ollama `gemma4:e4b`)

**Project Type**: Educational Python CLI curriculum scripts + shared helper module + test suite

**Performance Goals**: Each foundational lesson (`01`–`05`) executes in under 5 minutes on a
standard training PC (excluding one-time initial model download)

**Constraints**: No mocks, hardcoded answers, or test-bypass hacks in lab code; English syntax &
identifiers with beginner-friendly Korean comments; Lessons 2–5 MUST run offline without paid APIs

**Scale/Scope**: 8 numbered lesson scripts, 1 shared helper package (`rag_helpers/`), 1 Korean
`README.md`, 1 `backup/` archive, and 1 `tests/` suite

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Pre-Phase 0 Gate | Post-Phase 1 Gate | Notes |
| --- | --- | --- | --- |
| I. Target Audience & Pedagogical Clarity | PASS | PASS | 8 progressive steps + inline plain-Korean comments; no prior CS theory assumed |
| II. Evidence-Based Decisions (NON-NEGOTIABLE) | PASS | PASS | Grounded in CLT/scaffolding, LangChain/DeepLearning.AI, Ollama `gemma4:e4b`, Groq `429` docs, BGE-M3 normalization |
| III. Authentic Implementation (NON-NEGOTIABLE) | PASS | PASS | Real libraries/datasets in all labs; tests use real local fixtures & scrubbed recorded responses only |
| IV. Pragmatic TDD | PASS | PASS | `01`–`05` short procedural inspection; `rag_helpers/` & capstone helpers test-first via `pytest` |
| V. Multilingual & Pedagogical Code Standards | PASS | PASS | Specs/plans/code in English; Korean comments, `README.md`, conversation, and commit messages |

## Project Structure

### Documentation (this feature)

```text
specs/001-step-by-step-rag-curriculum/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output (/speckit-plan command)
├── data-model.md        # Phase 1 output (/speckit-plan command)
├── quickstart.md        # Phase 1 output (/speckit-plan command)
├── contracts/           # Phase 1 output (/speckit-plan command)
│   ├── llm_provider_contract.md
│   └── lesson_cli_contract.md
└── tasks.md             # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)

```text
27_RAG/
├── backup/                              # Preserved original files & pre-built DBs
│   ├── 01_settings.py
│   ├── 02_RAG.py
│   ├── 03_PDF_RAG.py
│   ├── faiss_car_prices/
│   └── chroma_db/
├── rag_helpers/                         # Shared modules (introduced after Lesson 1)
│   ├── __init__.py
│   ├── llm_provider.py                  # 2-way Groq + Ollama (gemma4:e4b) fallback
│   └── rag_utils.py                     # Reusable chunking/formatting/grounding helpers
├── tests/                               # Test-first pytest suite
│   ├── fixtures/                        # Scrubbed real API recordings & sample text/xlsx
│   ├── test_llm_provider.py
│   └── test_rag_utils.py
├── 01_settings_and_llm.py               # Lesson 1: Env check + inline 2-way baseline LLM
├── 02_chunking.py                       # Lesson 2: Document loading & text splitting
├── 03_embedding.py                      # Lesson 3: Text-to-vector embedding (BGE-M3)
├── 04_similarity.py                     # Lesson 4: Direct cosine similarity ranking
├── 05_vector_db.py                      # Lesson 5: FAISS storage & top-k retrieval
├── 06_tabular_rag.py                    # Lesson 6: Structured data RAG + refusal test
├── 07_pdf_rag.py                        # Lesson 7: Interactive baseline Chroma PDF RAG
├── 08_modern_pdf_rag.py                 # Lesson 8: Modern Markdown PDF RAG (pymupdf4llm)
├── README.md                            # Korean curriculum roadmap & setup guide
├── car_prices.xlsx                      # Existing tabular dataset
├── 전자정부웹사이트UIUX가이드라인.pdf     # Existing PDF dataset
└── pyproject.toml                       # Updated with langchain-ollama, pymupdf4llm & pytest (dev)
```

**Structure Decision**: Single-project root layout matching the existing repository's numbered
script convention (`01_`–`08_`), isolating shared 2-way LLM and RAG helpers under `rag_helpers/`
for Lessons 6–8 while keeping Lesson 1 self-contained (`FR-009`) and preserving legacy artifacts
in `backup/` (`FR-004`).

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No constitutional violations or deviations required.
