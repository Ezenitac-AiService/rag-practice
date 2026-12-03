# Data Model: Lesson Introduction Mermaid Diagrams

**Feature**: `009-docs-intro-mermaid` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/spec.md)

## Entities

### 1. Lesson Document (`docs/*.md`)

Represents one of the 25 instructional Markdown files in `docs/`.

| Field / Section | Constraint | Notes |
| --- | --- | --- |
| `filename` | Matches `00_*.md` or `[1-6][1-4]_*.md` | Total 25 files (`00` + 24 labs) |
| `h1_title` | First non-empty line, starts with `# ` | e.g., `# 11. 환경 설정과 LLM 단독 호출` |
| `metadata_lines` | Optional 0–3 lines before first `## ` | e.g., `실습 파일: ...`, `사용 자료: ...` (`00` has 0 lines) |
| `intro_mermaid` | **Required**, exactly 1 fenced ` ```mermaid ` block | Positioned after `h1_title`/`metadata_lines` and before first `## ` |
| `first_h2_heading` | `## 학습 목표` (`00`) or `## 앞 단계에서 이어받는 것` (`11`–`64`) | Must appear after `intro_mermaid` |
| `concept_ascii_block` | Existing ```` ```text ```` under `## 개념 설명` | Preserved untouched |

### 2. Introduction Mermaid Diagram

Represents the visual diagram embedded in `intro_mermaid`.

| Attribute | Rule |
| --- | --- |
| `fence_open` | Exact top-level ```` ```mermaid ```` (0-space indent) |
| `diagram_header` | One of `flowchart LR`, `flowchart TD`, `sequenceDiagram` |
| `node_count` | Concise: target `4` to `10` nodes/participants |
| `label_language` | Beginner-friendly Korean with standard acronyms (`LLM`, `RAG`, `PDF`, `FAISS`, `TTS`, `UI`) |
| `quoting_rule` | Node labels quoted (`["..."]`, `{"..."}`, `(["..."])`); edge labels with spaces/punctuation quoted (`-->|"..."|`) |
| `html_free` | No raw HTML tags (`<br>`, `<b>`, etc.) inside Mermaid source |
| `prior_step_rule` | Includes a prior-step artifact node only when it is a direct input/foundation for the current step |
| `fence_close` | Exact top-level ```` ``` ```` |

## Lesson Diagram Mapping (25 Files)

| Step | Document | Recommended Type | Core Flow / Focus |
| --- | --- | --- | --- |
| `00` | `00_설치와_환경점검.md` | `flowchart TD` | `uv` Python 3.12 env + `.env` + Ollama (`gemma4:e4b`) + local model check (Embedding/TTS) |
| `11` | `11_환경설정과_LLM단독호출.md` | `flowchart LR` | User Question → 2-way LLM (Groq → Ollama fallback) → Answer vs Internal PDF Hallucination Limit |
| `12` | `12_문서로딩과_청킹.md` | `flowchart LR` | PDF Document → Text Extraction → `chunk_size`/`chunk_overlap` Split → Searchable Text Chunks |
| `13` | `13_임베딩_벡터변환.md` | `flowchart LR` | Text Chunks → Local `BAAI/bge-m3` Model → 1024-dim Normalized Vectors |
| `14` | `14_코사인유사도_계산.md` | `flowchart LR` | Query Vector + Candidate Vectors (from `13`) → Dot Product / Cosine Similarity → Top Match |
| `15` | `15_FAISS_벡터DB.md` | `flowchart LR` | `car_prices.xlsx` Rows → `bge-m3` Vectors → Save to FAISS Index → Query Top-k Retrieval |
| `21` | `21_엑셀표_RAG.md` | `flowchart LR` | Saved FAISS Index (from `15`) + User Question → Top-k Rows → 2-way LLM → Grounded Answer |
| `22` | `22_기본_PDF_RAG.md` | `flowchart LR` | PDF → Plain Text Chunks → Chroma Vector DB → Top-k Retrieval → 2-way LLM Q&A |
| `23` | `23_현대적_마크다운_PDF_RAG.md` | `flowchart LR` | PDF → Markdown Structure-Preserving Extraction (`pymupdf4llm`) → Chroma DB → Higher-Quality LLM Answer |
| `31` | `31_Streamlit_웹UI_기초.md` | `sequenceDiagram` | User Browser ↔ Streamlit `st.chat_input` / `st.session_state.messages` ↔ Echo Response |
| `32` | `32_Streamlit_기본_웹챗봇.md` | `sequenceDiagram` | User Browser → Streamlit `session_state` History → 2-way LLM (`invoke_with_fallback`) → AI Reply |
| `33` | `33_Streamlit_PDF_RAG_챗봇.md` | `flowchart LR` | Pre-built PDF Chroma DB + User Query → Retrieve Context → 2-way LLM → Web Answer with Sources |
| `34` | `34_세션_문서업로드_RAG.md` | `flowchart LR` | Browser Upload (PDF/TXT/MD) → Session-Only Temp Vector DB (`session_state`) → Query → Answer (Reset on Refresh) |
| `41` | `41_영구_카테고리_컬렉션_기초.md` | `flowchart LR` | Document + Category Name → Hash-Based Duplicate Check → Persistent Chroma Collection (`./chroma_db_category_base`) |
| `42` | `42_카테고리_영구_RAG_챗봇.md` | `flowchart LR` | Sidebar Category Select / Upload → Persistent Category Collections → Filtered Search → 2-way LLM Answer |
| `43` | `43_다중포맷_문서파싱_기초.md` | `flowchart LR` | 6 Formats (`PDF`, `TXT`, `MD`, `HTML`, `XLSX`, `PPTX`) → Format-Specific Parser → Unified Text Chunks |
| `44` | `44_다중포맷_카테고리_RAG_챗봇.md` | `flowchart LR` | Multi-Format Upload (from `43`) → Persistent Category DB (from `42`) → Cross-Format Retrieval → Cited Answer |
| `51` | `51_영문위키_교차언어_기초.md` | `flowchart LR` | English `wine_wiki_articles.json` → `bge-m3` Multilingual Embedding → Korean Question → Cross-Lingual Top-k |
| `52` | `52_WineWiki_교차언어_웹RAG.md` | `flowchart LR` | Korean Question → Persistent Wine Wiki Chroma DB (`./chroma_db_wine`) → English Evidence → Korean LLM Answer |
| `53` | `53_멀티모달_Vision_기초.md` | `flowchart LR` | Food Image (`sample_food.jpg`) → Resize/Base64 (<4MB) → 2-way Vision (Groq → Ollama) → Dish Analysis |
| `54` | `54_음식사진_와인소믈리에_RAG.md` | `flowchart LR` | Food Photo → Vision Dish Analysis (or Non-Food Refusal) → Wine Wiki Search → Sommelier Recommendation |
| `61` | `61_로컬_한국어_TTS_기초.md` | `flowchart LR` | Korean Text → Local Supertonic ONNX TTS (CPU) → `.wav` Audio File (`outputs/stage61_korean_base.wav`) |
| `62` | `62_로컬_한국어_TTS_모듈화.md` | `flowchart LR` | Raw AI Answer Text → Clean Markdown & Chunk (`tts_service.py`) → Cached Local TTS → WAV Bytes |
| `63` | `63_음성지원_기본_웹챗봇.md` | `sequenceDiagram` | User → Streamlit + 2-way LLM (`32`) → Text Answer → Optional `st.audio` Korean Voice (`62`) |
| `64` | `64_음성지원_통합_RAG_챗봇.md` | `flowchart TD` | Sidebar Mode Switch → [Category Multi-Format RAG (`44`) / Food Vision Sommelier (`54`)] → 2-way LLM → Text + `st.audio` TTS (`62`) |
