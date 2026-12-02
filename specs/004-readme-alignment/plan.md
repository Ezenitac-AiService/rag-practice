# Implementation Plan: README Alignment & Per-Lesson Instructor Guides (`docs/`)

**Branch**: `004-readme-alignment` | **Date**: 2026-12-02 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/004-readme-alignment/spec.md)

**Input**: Feature specification from `/specs/004-readme-alignment/spec.md`

## Summary

Rewrite `README.md` to serve as a complete, accurate onboarding portal (covering all 6 environment variables, full workspace directory map, `uv sync`/`uv init` setup, 6-category 24-stage roadmap with direct `docs/` links, runtime/troubleshooting notes, and unit/integration test commands) and create 25 Korean teaching Markdown guides under `docs/` (`00_설치와_환경점검.md` + `11`–`64` 1:1 lesson guides) modeled after `/home/silverwoods/DEV/CODE/python/21_LLM_API/ollama/docs/`.

## Technical Context

**Language/Version**: Markdown documentation describing Python 3.12 (`uv`) curriculum  
**Primary Dependencies**: None (pure documentation feature; verification uses Python stdlib link-checker + `pytest`)  
**Storage**: `README.md` and `docs/*.md` (25 files)  
**Testing**: Relative-link integrity script + stale stage-number check + `uv run pytest -v`  
**Target Platform**: Windows 10 & Ubuntu Desktop 26.10 trainees/instructors  
**Project Type**: Documentation & pedagogical guide suite  
**Performance Goals**: Concise, scannable guides (~50–120 lines per lesson guide) with ASCII diagrams and tables  
**Constraints**: Every command, filename, environment variable (noting `53` reads `OLLAMA_MODEL` while `54`/`64` read `OLLAMA_VISION_MODEL`), and test marker note (all 45 existing tests are offline unit tests; `integration` marker is reserved in `pyproject.toml`) in `README.md` and `docs/` MUST match the actual `.py` implementation; `README.md` acts as portal/quickstart/reference while `docs/00_설치와_환경점검.md` holds deep OS setup (Diátaxis boundary); all relative Markdown links MUST resolve cleanly  
**Scale/Scope**: 1 updated `README.md` + 25 new `docs/*.md` files

## Constitution Check

- **I. Target Audience & Pedagogical Clarity**: PASS — Guides use plain Korean, visual ASCII diagrams, verification tables, limitations-to-next-step bridges, and troubleshooting tables.
- **II. Evidence-Based Decisions**: PASS — All 6 environment variables, directory names, file formats, and behaviors were audited directly from `11`–`64` and `rag_helpers/`.
- **III. Authentic Implementation**: PASS — No fabricated commands or unverified paths.
- **IV. Pragmatic TDD**: PASS — Link integrity and stale-reference checks verify all 26 Markdown files automatically.
- **V. Multilingual Standards**: PASS — `README.md` and `docs/*.md` in clear Korean; `specs/` in English.

## Project Structure

### Documentation (this feature)

```text
specs/004-readme-alignment/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── tasks.md
```

### Target Files in Repository

```text
README.md                                      # Rewritten portal: setup, 6 env vars, dir map, 24-stage roadmap + docs/ links, tests
docs/
├── 00_설치와_환경점검.md
├── 11_환경설정과_LLM단독호출.md ... 15_FAISS_벡터DB.md
├── 21_엑셀표_RAG.md ... 23_현대적_마크다운_PDF_RAG.md
├── 31_Streamlit_웹UI_기초.md ... 34_세션_문서업로드_RAG.md
├── 41_영구_카테고리_컬렉션_기초.md ... 44_다중포맷_카테고리_RAG_챗봇.md
├── 51_영문위키_교차언어_기초.md ... 54_음식사진_와인소믈리에_RAG.md
└── 61_로컬_한국어_TTS_기초.md ... 64_음성지원_통합_RAG_챗봇.md
```

## Implementation Phases

1. **Phase 1 — Setup Guide**: Create `docs/00_설치와_환경점검.md`.
2. **Phase 2 — Core & Domain RAG Guides (`10`s & `20`s)**: Create `docs/11_*.md`–`docs/15_*.md` and `docs/21_*.md`–`docs/23_*.md`.
3. **Phase 3 — Web Chatbot & Category/Format Guides (`30`s & `40`s)**: Create `docs/31_*.md`–`docs/34_*.md` and `docs/41_*.md`–`docs/44_*.md`.
4. **Phase 4 — Cross-Lingual, Vision & Voice AI Guides (`50`s & `60`s)**: Create `docs/51_*.md`–`docs/54_*.md` and `docs/61_*.md`–`docs/64_*.md`.
5. **Phase 5 — `README.md` Rewrite & Verification**: Rewrite `README.md` with full directory map, 6 env vars, 24-stage roadmap linked to `docs/`, runtime/troubleshooting, and testing guide; run link-integrity check and `pytest`.
