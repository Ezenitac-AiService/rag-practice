# Research & Concept First-Appearance Map

## 1. Pedagogical Research Findings
- **Cognitive Load Theory (Sweller)**: Novices benefit from worked-example explanations on first exposure, followed by *guidance fading* and elimination of the *redundancy effect* (do not re-explain trivial syntax or repeat full tutorials from earlier steps).
- **PEP 8 & Projector Readability**: Wrap comments at `<= 79` characters so lines never wrap awkwardly or scroll horizontally on classroom projectors; explain *why* and non-obvious idioms (e.g., `:=`, `@dataclass`, decorators) rather than stating `import os` or `x = 1`.

## 2. Canonical Concept First-Appearance Map (`11`–`64`)

| Stage / File | First-Appearance Concepts to Explain Thoroughly | Canonical Earlier Pointers (Omit Duplicate Tutorials) |
| --- | --- | --- |
| `11`–`15` (`11_settings_and_llm.py`–`15_vector_db.py`) | `.env`, LLM fallback, PDF loading/chunking/overlap, embeddings, cosine similarity, FAISS | — |
| `21`–`23` (`21_tabular_rag.py`–`23_modern_pdf_rag.py`) | `rag_helpers/` modularization, tabular formatting, Chroma persistence, markdown header splitting | `11`–`15` |
| `31`–`32` (`31_streamlit_ui_base.py`, `32_streamlit_chatbot.py`) | **Canonical Streamlit chat baseline**: `st.set_page_config`, `st.session_state`, `st.chat_message`, `st.chat_input`, `:=` walrus operator, multi-turn `SystemMessage`/`HumanMessage`/`AIMessage` | `11`, `21` |
| `33_streamlit_rag_chatbot.py` | `@st.cache_resource`, conditional Chroma load vs first-time PDF indexing, `as_retriever`, `st.sidebar` & `st.rerun()`, `st.expander`, `@dataclass`, `st.selectbox`, `st.text_area`, `st.button(..., width="stretch")`, source citation footer, RAG Triad self-evaluation | `32_streamlit_chatbot.py`, `23_modern_pdf_rag.py` |
| `34_web_doc_upload_rag.py` | `st.file_uploader`, `UploadedFile` (`name`, `getvalue()` bytes), `parse_uploaded_bytes`, session-isolated `FAISS.from_documents` + `merge_from` / in-memory vector store limits | `32_streamlit_chatbot.py`, `33_streamlit_rag_chatbot.py` |
| `41`–`42` (`41_category_store_base.py`, `42_category_rag_chatbot.py`) | `CategoryVectorStore`, collection isolation, idempotent re-upload, category selection UI | `32_streamlit_chatbot.py`, `34_web_doc_upload_rag.py` |
| `43`–`44` (`43_multiformat_parser_base.py`, `44_multiformat_rag_chatbot.py`) | 6-format parsing (`txt/md/pdf/html/pptx/xlsx`), legacy `.ppt` guidance, multi-file upload (`accept_multiple_files=True`) | `34_web_doc_upload_rag.py`, `42_category_rag_chatbot.py` |
| `51`–`52` (`51_wine_wiki_base.py`, `52_wine_wiki_rag.py`) | Wikipedia API snapshot, cross-lingual Korean->English retrieval, `st.status`/progress UI | `33_streamlit_rag_chatbot.py`, `42_category_rag_chatbot.py` |
| `53`–`54` (`53_vision_base.py`, `54_wine_sommelier_vision_rag.py`) | Multimodal Vision call, image resize & base64 data URI, `st.image`, image+RAG fusion | `34_web_doc_upload_rag.py`, `52_wine_wiki_rag.py` |
| `61`–`64` (`61_local_korean_tts_base.py`–`64_voice_rag_chatbot.py`) | Local Korean TTS synthesis, WAV bytes, `st.audio`, `st.toggle`/voice mode + RAG/Vision integration | `32_streamlit_chatbot.py`, `54_wine_sommelier_vision_rag.py` |
