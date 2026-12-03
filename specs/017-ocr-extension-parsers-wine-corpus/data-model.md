# Data Model: Step 25 OCR, Stage 4x Parsers & Wine Corpus

## 1. `WineWikiSnapshotCorpus` (`data/wine_wiki_articles.json`)

| Field | Type | Constraint |
| --- | --- | --- |
| `articles` | `list[dict]` | At least `35` articles (`>= 35`), each with non-empty `title`, `url`, `extract`, `fetched_at` |

## 2. `ExtensionParserStep` (`43`–`47`)

- Each CLI step (`43_txt_md_parser_base.py` .. `47_pdf_parser_base.py`) targets its assigned extension(s), runs offline without Streamlit, and outputs `[filename (ext)]` preview lines (or `.ppt` conversion guidance in `45`).
