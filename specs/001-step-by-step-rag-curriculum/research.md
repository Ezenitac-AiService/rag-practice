# Research Findings: Step-by-Step RAG Curriculum

**Feature**: `001-step-by-step-rag-curriculum` | **Date**: 2026-12-01

## 1. Pedagogical Progression & Cognitive Load Management

- **Decision**: Organize the curriculum into 8 sequential lessons: (1) Environment Setup & Baseline LLM ("Why RAG?"), (2) Document Loading & Chunking, (3) Embedding, (4) Similarity (small-scale in-memory comparison), (5) Vector Database (storage & top-k retrieval), (6) Structured/Tabular Data RAG, (7) Interactive Baseline PDF Document Q&A RAG, and (8) Modern-Trend PDF RAG Upgrade (`pymupdf4llm` Markdown extraction + `MarkdownHeaderTextSplitter`), plus a Korean `README.md` roadmap.
- **Rationale**: Cognitive Load Theory (CLT) and scaffolding research show that novices experience working-memory overload when high *element interactivity* is introduced at once (as in the original `02_RAG.py`, which combines embeddings, FAISS, pandas, prompts, LCEL pipes, and LLM calls in 88 lines). Separating motivation ("Why RAG?"), each isolated building block, and a two-stage capstone ("black-box to glass-box" and "worked example to independent practice") keeps intrinsic load manageable for non-CS-major learners (high school diploma or above).
- **Alternatives considered**:
  - Keeping the original 3-file structure (`01_settings.py`, `02_RAG.py`, `03_PDF_RAG.py`): Rejected because `02_RAG.py` jumps directly to a complete RAG pipeline without explaining chunking, embeddings, similarity, or vector stores independently.
  - DeepLearning.AI / LangChain pipeline order (Vector DB before Similarity): Rejected for this beginner cohort because comparing 3–5 sentences directly in memory first makes similarity scores transparent before a vector store abstracts them behind `.as_retriever()`.

## 2. 2-Way LLM Provider & Groq Free-Tier Rate-Limit Fallback

- **Decision**: Use `langchain-groq` (`ChatGroq`, model `llama-3.3-70b-versatile`) as the default cloud provider when `GROQ_API_KEY` is configured, and `langchain-ollama` (`ChatOllama`, model `gemma4:e4b`) as the local provider when `LLM_PROVIDER=ollama`, when `GROQ_API_KEY` is absent, or when Groq returns a `429` / `RateLimitError` (or connection/auth failure if Ollama is running locally).
- **Rationale**:
  - Official Ollama documentation confirms `gemma4:e4b` (Gemma 4 Effective 4B, 128K context, ~6–10 GB RAM/VRAM) is invoked via `ollama run gemma4:e4b` and integrated in LangChain via `langchain_ollama.ChatOllama(model="gemma4:e4b")`.
  - Groq free-tier documentation for `llama-3.3-70b-versatile` enforces organization-wide limits (~30 RPM, ~1,000 RPD, ~8,000–12,000 TPM, ~100,000–200,000 TPD), returning HTTP `429 Too Many Requests` (`groq.RateLimitError`). In a classroom setting, TPM/TPD limits are easily reached. Automatic fallback to local `ChatOllama("gemma4:e4b")` prevents classroom interruptions while allowing explicit override via `LLM_PROVIDER` (`auto` | `groq` | `ollama`).
  - Per user specification, this 2-way logic is written **inline** in Lesson 1 (`01_settings_and_llm.py`) on first introduction and extracted into a shared, test-verified module (`rag_helpers/llm_provider.py`) for Lessons 6, 7, and 8.
- **Alternatives considered**:
  - Falling back only to another Groq model (`llama-3.1-8b-instant`): Rejected because daily/organization TPD limits or offline classrooms still block cloud-only fallback; local `gemma4:e4b` guarantees offline resilience.
  - Extracting `rag_helpers/llm_provider.py` in Lesson 1 as well: Rejected because hiding provider setup behind an import on Day 1 reduces transparency for beginners.

## 3. Embeddings & Transparent Similarity Calculation

- **Decision**: Keep `HuggingFaceEmbeddings(model_name="BAAI/bge-m3", model_kwargs={"device": "cpu"}, encode_kwargs={"normalize_embeddings": True})` for local CPU embeddings in Lessons 3–7, and compute Lesson 4 similarity directly with `numpy` dot product (`doc_vecs @ query_vec`), explaining clearly in Korean comments why L2-normalized vectors make dot product equal to cosine similarity.
- **Rationale**: `BAAI/bge-m3` is already in `pyproject.toml` (`langchain-huggingface`, `sentence-transformers`), runs locally on CPU without paid API keys, supports Korean and English well, and outputs L2-normalized dense vectors (1,024 dimensions) when `normalize_embeddings=True`. Using `numpy` dot product in Lesson 4 avoids adding heavy extra math wrappers while letting beginners inspect exact `[0.0, 1.0]`-range similarity scores.
- **Alternatives considered**:
  - Paid cloud embedding APIs: Rejected because Lessons 2–5 must run locally without paid API credentials (`FR-009`, `Edge Cases`).

## 4. Document Loading, Chunking, and Vector Store Persistence

- **Decision**:
  - Lesson 2 demonstrates loading text/PDF (`PyMuPDFLoader` from `langchain-community` / `pymupdf`) and splitting with `RecursiveCharacterTextSplitter`, filtering whitespace-only chunks (`[s for s in splits if s.page_content.strip()]`) and reporting friendly Korean errors on missing/empty files.
  - Lesson 5 and Lesson 6 use `FAISS` (`faiss-cpu`) for local vector storage on tabular vehicle data (`car_prices.xlsx`), and Lesson 7 uses `Chroma` (`langchain-chroma`) for persistent PDF Q&A (`전자정부웹사이트UIUX가이드라인.pdf`), matching existing dependencies in `pyproject.toml`.
  - Pre-existing starter scripts (`01_settings.py`, `02_RAG.py`, `03_PDF_RAG.py`) and pre-generated DB directories (`faiss_car_prices/`, `chroma_db/`) are moved to `backup/` so learners witness fresh index creation on first run.
- **Rationale**: Preserves continuity with `pyproject.toml` and existing datasets while cleanly separating each concept and fixing existing typos (`uv pytohn`, `ud add`, conflicting Ollama vs HuggingFace comments in `01_settings.py`).
- **Alternatives considered**:
  - Replacing `FAISS` and `Chroma` with a single vector store: Rejected because seeing both an in-memory/local-file index (`FAISS`) and a persistent collection store (`Chroma`) reinforces the general "Vector Database" concept rather than tying learners to one vendor.

## 5. Verification & Cost-Safe Testing Strategy

- **Decision**:
  - Lessons 1–5 (`01_settings_and_llm.py` through `05_vector_db.py`) are short sequential scripts verified by direct execution and runtime output inspection (Constitution Principle IV).
  - Shared module `rag_helpers/llm_provider.py` and reusable capstone helpers (e.g., `rag_helpers/rag_utils.py` or testable functions in Lessons 6–8) are verified test-first with `pytest`:
    - Unit, boundary, and error-path tests run offline using real local inputs, real `numpy` / `RecursiveCharacterTextSplitter` / local `FAISS` or `Chroma` temp directories, and **recorded real API response fixtures** (scrubbed of API keys/PII) per Constitution Principle III's Recorded Real-Response Exception.
    - Optional live integration tests are marked with `@pytest.mark.integration` so `pytest` passes deterministically in offline/CI environments without mocks or hardcoded answers in lab code.
- **Alternatives considered**:
  - Mocking `ChatGroq` / `ChatOllama` inside lab code or using fake stub classes in `rag_helpers/`: Rejected as a direct violation of Constitution Principle III (`NON-NEGOTIABLE`).
