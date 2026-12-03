# Research & Feasibility Notes: OCR Engine, Stage 4x Split & Wine Wikis

## 1. Local OCR Engine (`rapidocr-onnxruntime`)
- **Decision**: Bundle `rapidocr-onnxruntime` in `pyproject.toml`.
- **Rationale**: Requires zero OS-level binaries (no `tesseract.exe` or `apt install tesseract-ocr` needed on Windows 10/Linux), runs on CPU, and recognizes both Korean and English text from rendered PDF pages (`pymupdf` `get_pixmap`) or images.

## 2. Stage 4x Per-Extension Subdivision (`43`–`48`)
- `43_txt_md_parser_base.py`: `.txt` and `.md` plain/header text extraction
- `44_html_parser_base.py`: `.html` parsing + `<script>`/`<style>` removal (`BeautifulSoup`)
- `45_pptx_parser_base.py`: `.pptx` slide body + speaker notes extraction (`python-pptx`) + legacy `.ppt` conversion guidance
- `46_xlsx_parser_base.py`: `.xlsx` sheet/row reading (`openpyxl`, `data_only=True`)
- `47_pdf_parser_base.py`: `.pdf` page text extraction (`pymupdf`)
- `48_multiformat_rag_chatbot.py`: Unified multi-format web RAG chatbot (renamed from `44_multiformat_rag_chatbot.py`)

## 3. Wine Knowledge Corpus & External Wine Wiki Feasibility Review
- **Selected for `017`**: Expand `DEFAULT_WINE_TOPICS` in `rag_helpers/wine_wiki.py` to `40` curated English Wikipedia wine articles (grape varieties, Bordeaux/Burgundy/Champagne/Chianti/Rioja/Napa/Barolo/Tuscany/Mosel/Rhône, Terroir, Tannin, Winemaking, Oak, Rosé, Sparkling/Fortified/Port/Sherry, Wine tasting, Decanting, Sommelier, etc.) and bundle them in `data/wine_wiki_articles.json` via MediaWiki `api.php` (`CC-BY-SA`, 100% reproducible, zero anti-bot blocking).
- **External Dedicated Wine Wiki Feasibility (for future consideration)**:
  - **Fandom Wine Wiki (`wine.fandom.com`)**: Runs MediaWiki (`CC-BY-SA`) with community wine region/variety articles; technically accessible via MediaWiki `api.php` if `robots.txt` and Fandom Terms of Use rate limits are respected, though article depth/completeness varies compared to Wikipedia.
  - **Wine Folly / Global Wine Database (`db.wine`)**: Commercial structured ontology & developer API (acidity, pH, pairings, appellations); not an open public wiki for free classroom scraping.
