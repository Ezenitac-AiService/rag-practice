# Transition Audit & Subdivision Decisions (`11`–`64`)

## 1. Full `11`–`64` Steep-Jump Audit

| Transition | Newly Introduced Concepts | Assessment | Action in `016` |
| --- | --- | --- | --- |
| `11`→`15` | `.env`+LLM → Chunking → Embedding → Cosine → FAISS | Smooth (1 concept per step) | Keep |
| `15`→`21` | Reuses `./faiss_car_prices` + `11` LLM + `rag_helpers/` | Smooth | Keep |
| `21`→`22` | Tabular FAISS → PDF `PyPDFLoader` + Q&A | Smooth | Keep |
| **`22`→`23`** | `pymupdf4llm` Markdown + `MarkdownHeaderTextSplitter` + `Chroma` + RAG all at once | **Steep Jump** | **Subdivide**: `23_markdown_pdf_base.py` → `24_modern_pdf_rag.py` |
| `31`→`32` | Echo UI → Multi-turn LLM Chatbot | Smooth | Keep |
| `32`→`33` | Chatbot → `@st.cache_resource` + `Chroma` + `st.sidebar` + Triad panel | Moderate (commented in `015`, reuses `Chroma` from `24`) | Keep |
| **`33`→`34`** | Fixed PDF RAG → `st.file_uploader` + `getvalue()` + `parse_uploaded_bytes` + `FAISS` all at once | **Steep Jump** | **Subdivide**: `34_streamlit_file_upload_base.py` → `35_web_doc_upload_rag.py` |
| `35`→`41`→`42` | `41_category_store_base.py` already bridges `42` | Smooth | Keep |
| `42`→`43`→`44` | `43_multiformat_parser_base.py` already bridges `44` | Smooth | Keep |
| `44`→`51`→`52` | `51_wine_wiki_base.py` already bridges `52` | Smooth | Keep |
| `52`→`53`→`54` | `53_vision_base.py` already bridges `54` | Smooth | Keep |
| `54`→`61`→`64` | `61` + `62` + `63` already bridge `64` | Smooth | Keep |
