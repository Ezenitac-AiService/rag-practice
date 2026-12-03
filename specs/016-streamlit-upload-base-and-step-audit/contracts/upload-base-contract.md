# Contract: `34_streamlit_file_upload_base.py` & `23_markdown_pdf_base.py`

## 1. `34_streamlit_file_upload_base.py` (Streamlit Upload & Server Save Base)
- **Title / Stage Marker**: `34단계` (shown in `st.title` and `단계 안내` expander: `33단계` → `34단계` → `35단계`)
- **Upload Widget**: `st.file_uploader("서버로 보낼 파일 선택", type=["txt", "md", "pdf"], key="stage34_uploader")`
- **Metadata Display**: Shows `filename`, `size_bytes`, `mime_type` when a file is selected
- **Save Action**: `st.button("서버 폴더에 저장", key="save_upload_btn", width="stretch")` writes sanitized bytes to `outputs/stage34_uploads/<filename>`
- **Saved Files List & Reset**: Lists saved files with sizes; `st.button("저장 폴더 비우기", key="clear_uploads_btn", width="stretch")` removes saved files in `outputs/stage34_uploads/`
- **No RAG/LLM**: Zero imports or calls to `FAISS`, `Chroma`, `HuggingFaceEmbeddings`, or `invoke_with_fallback`.

## 2. `23_markdown_pdf_base.py` (PDF-to-Markdown & Header Split Base)
- **Stage Marker**: `23단계` (`[이전 단계] 22단계` → `[이번 단계] 23단계` → `[다음 단계] 24단계`)
- **Behavior**: Converts `전자정부웹사이트UIUX가이드라인.pdf` via `pymupdf4llm.to_markdown()`, splits via `split_markdown_with_headers()`, and prints page/chunk counts + first header-rich sample chunk without Chroma or LLM calls.
