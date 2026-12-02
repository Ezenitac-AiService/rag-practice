# Data Model & Artifacts: Stepwise Two-Digit Curriculum Realignment

**Feature**: `003-stepwise-base-labs`  
**Date**: 2026-12-02

## 1. Curriculum Structure Entity

- **Category (`10`s–`60`s)**: Thematic learning unit represented by the tens digit (`1` = RAG Fundamentals, `2` = Domain RAG, `3` = Web Chatbot, `4` = Persistent Category & Multi-Format, `5` = Cross-Lingual Wiki & Vision, `6` = Local Korean TTS & Voice AI).
- **Step (`1`–`5`)**: Sequential progression within a category represented by the ones digit. Every category introduces its core concept standalone (`x1` or `11`–`15`) before applying or modularizing it (`x2+`).

## 2. Bundled Sample Fixtures (`data/samples/`)

Used by `43_multiformat_parser_base.py` and `53_vision_base.py` (with root `car_prices.xlsx` and `전자정부웹사이트UIUX가이드라인.pdf` reused directly):

| Path | Purpose | Used By |
| --- | --- | --- |
| `data/samples/sample.txt` | Plain UTF-8 text sample | `43_multiformat_parser_base.py` |
| `data/samples/sample.md` | Markdown headings & bullet sample | `43_multiformat_parser_base.py` |
| `data/samples/sample.html` | HTML with `<script>`/`<style>` noise tags + body text | `43_multiformat_parser_base.py` |
| `data/samples/sample.pptx` | PowerPoint slide body + speaker notes sample | `43_multiformat_parser_base.py` |
| `data/samples/sample_food.jpg` | Lightweight food photo (~50–150KB JPEG) for Vision testing | `53_vision_base.py` |

## 3. Runtime Storage Isolation

| Path | Owner | Git Status |
| --- | --- | --- |
| `chroma_db_category_base/` | `41_category_store_base.py` (isolated demo) | Gitignored |
| `chroma_db_categories/` | `42`, `44`, `64` (persistent user categories) | Gitignored |
| `data/wine_wiki_articles.json` | Shared by `51`, `52`, `54`, `64` | Tracked/reused snapshot |
| `outputs/` | `61`, `62` generated `.wav` files | Gitignored |
