# Data Model: Lab Actual Output vs. Lesson Topic Audit & Alignment

**Feature**: `012-lab-output-topic-audit` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/012-lab-output-topic-audit/spec.md)

## Entities

### 1. Lab Output Audit Record (`audit-report.md`)

Represents the verified audit entry for one of the 24 curriculum labs (`11`–`64`).

| Field | Constraint | Notes |
| --- | --- | --- |
| `step_id` | `"11"` through `"64"` (`24` total) | Covers all 6 categories (`10`–`60`) |
| `mode` | `"CLI"` or `"Streamlit"` | `14` CLI labs + `10` Streamlit labs |
| `script_path` | Existing `[1-6][0-9]_*.py` | Verified executable |
| `doc_path` | Matching `docs/[1-6][0-9]_*.md` | Source of `## 학습 목표` & `## 단계별 실습` |
| `expected_signals` | Non-empty list of topic signals | Derived from `docs/*.md` |
| `observed_evidence` | Verbatim excerpt / widget state | Captured from real execution (never guessed) |
| `warnings_observed` | Count & text (`0` target after fix) | Checks `DeprecationWarning`, `RapidOCR`, etc. |
| `verdict` | `"Aligned"` or `"Gap Found"` (and `"Resolved"` post-fix) | Must end `0` unresolved gaps |
| `gap_type` | `"Output Gap"` / `"Doc Alignment Gap"` / `"None"` | Per `FR-003` |

### 2. Pedagogical Output Signal Matrix (24 Steps)

| Category | Steps | Core Pedagogical Output Signals Expected |
| --- | --- | --- |
| `10` Basics | `11`–`15` | `11`: 2-way provider + internal PDF limit; `12`: PDF pages + overlap chunks + sample; `13`: `bge-m3` 1024-dim + unit norm; `14`: cosine similarity scores (`-1..+1`) + semantic ranking; `15`: FAISS save + Top-3 retrieval |
| `20` Domain RAG | `21`–`23` | `21`: FAISS retrieval + grounded answer + refusal; `22`: Chroma save + Q&A + page/source citation + refusal; `23`: non-empty `h1/h2/h3` metadata + 33p table comparison + refusal |
| `30` Web UI | `31`–`34` | `31`: echo chat + `session_state` history; `32`: 2-way LLM reply + history; `33`: `**참고 출처:**` + refusal; `34`: uploaded doc session FAISS + `**참고 출처:**` |
| `40` Persistent | `41`–`44` | `41`: collection isolation + duplicate source replacement; `42`: category select + isolated search + `**참고 출처:**`; `43`: 6 formats parsed + `.ppt` guidance; `44`: multi-format upload + `**참고 출처:**` + `.ppt` safety |
| `50` Multimodal | `51`–`54` | `51`: English Wine Wiki + Korean query Top-2; `52`: Korean recommendation + Wikipedia URLs; `53`: image resize/Base64 + 2-way Vision dish text; `54`: non-food refusal + food wine pairing + URLs |
| `60` Voice TTS | `61`–`64` | `61`: local Korean `.wav` generated (`stage61_korean_base.wav`); `62`: sanitized text + WAV bytes + RTF `< 1.0`; `63`: chat reply + `st.audio` WAV; `64`: dual-mode RAG/Sommelier + `**참고 출처:**` + `st.audio` |
