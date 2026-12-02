# Quickstart: Stepwise Two-Digit Curriculum (`11`–`64`)

## Run New Standalone Base Lessons

```bash
# 31: Minimal Web Chat UI Base (no LLM/RAG)
uv run streamlit run 31_streamlit_ui_base.py

# 41: Persistent Category Collection Base (isolated chroma_db_category_base/)
uv run python 41_category_store_base.py

# 43: Multi-Format Document Parsing Base (uses data/samples/ on Enter)
uv run python 43_multiformat_parser_base.py

# 51: English Wine Wiki & Cross-Lingual Retrieval Base (reuses data/wine_wiki_articles.json)
uv run python 51_wine_wiki_base.py

# 53: Multimodal Vision Base (uses data/samples/sample_food.jpg on Enter)
uv run python 53_vision_base.py
```

## Verify Full Curriculum & Tests

```bash
# Syntax-check all 24 lesson scripts
uv run python -m py_compile [1-6][0-9]_*.py

# Run all helper & integration unit tests
uv run pytest -v
```
