# Feature Specification: Web, Multimodal, and Voice RAG Curriculum Expansion

**Feature Branch**: `002-multimodal-web-rag-curriculum`

**Created**: 2026-12-01

**Status**: Draft

**Input**: User description: "교안에 추가 단계 증설: 웹 프레임워크(Streamlit) 챗봇, 웹 문서 등록 RAG 챗봇, 다양한 문서 형식(txt, md, html, pdf, ppt, xlsx 등) 지원 개선판, 와인 위키 수집 RAG + 음식 사진 기반 와인 추천 챗봇, 음성 답변(로컬 한국어 TTS) 챗봇. 작성 환경 N100/Ubuntu 26.10, 실습 환경 i7-4770/16GB/GTX 960 2GB/Windows 10."

## Clarifications

### Session 2026-12-01

- Q: How and from where should Wine Wiki data be collected for Stage 14? → A: Option A (English Wikipedia): Provide a reproducible collection script that fetches real English Wikipedia wine/pairing articles via the official Wikipedia API and saves them locally, demonstrating cross-lingual semantic retrieval where Korean food queries match English Wine Wiki entries via multilingual embeddings (`BAAI/bge-m3`).
- Q: Which Vision provider architecture should Stage 15 use to analyze uploaded food photos? → A: 2-way Groq-primary + Ollama-fallback: Use Groq native multimodal `qwen/qwen3.8-27b` (overridable via `GROQ_VISION_MODEL`) as primary with automatic fallback to local Ollama `gemma4:e4b` when credentials are missing, the model is unavailable, or `429` rate limits occur.
- Q: How should Stage 13 handle legacy binary `.ppt` files versus `.pptx`? → A: Option A: Parse `.txt`, `.md`, `.html`, `.pdf`, `.pptx`, and `.xlsx` natively in pure Python, and display a clear Korean guidance message prompting users to re-save legacy `.ppt` files as `.pptx`.
- Q: How should uploaded documents be scoped and persisted in the web upload RAG stages? → A: Progressive A → B expansion (Stages 11–12): Stage 11 uses session-isolated document upload so learners verify clean single-session retrieval first (experiencing loss on refresh), and Stage 12 adds persistent category/collection management so learners can create categories, add documents into specific collections, and query by category.
- Q: How should the local Korean TTS stages be structured and triggered? → A: 3-step progressive TTS expansion (Stages 16–18) with an auto-voice toggle (default ON): (Stage 16) standalone local Korean TTS script, (Stage 17) voice-enabled basic Streamlit chatbot (no RAG yet), and (Stage 18) voice-enabled RAG web chatbot (combining category document RAG and Wine Sommelier with optional voice synthesis toggle).
- Q: Should Stage 14 include a pre-fetched local Wine Wiki snapshot in the repository alongside the collection script? → A: Option A: Commit a pre-fetched local snapshot of real English Wikipedia wine/pairing articles alongside the reproducible Wikipedia API collection script so offline classrooms and tests run immediately while learners can also re-fetch or expand the dataset.
- Q: How should Stages 12–13 handle re-uploading a file with the same filename into the same category? → A: Option A: Replace/overwrite existing chunks for that filename within the target category (idempotent re-upload) and report the updated chunk count.
- Q: What should the Stage 15 (and Stage 18) Food-Photo Vision Sommelier do when a non-food image is uploaded? → A: Option A: Detect non-food images in the Vision step and return a polite Korean refusal asking for a food photo without recommending wines.
- Q: How should Stage 18 switch between Category Document RAG and Wine Sommelier, and should Wine Sommelier mode support food-photo uploads? → A: Option A: Provide an explicit sidebar mode selector ("문서 카테고리 RAG" vs "와인 소믈리에") where Wine Sommelier mode supports both text queries and food-photo uploads, with voice synthesis active in both modes.
- Q: How should Stages 16–18 preprocess assistant responses containing Markdown, URLs, citations, or long text before local Korean TTS synthesis? → A: Option A: Keep full Markdown and citations in the visible chat UI, while stripping Markdown syntax, URLs, and citation brackets and truncating at sentence boundaries to a safe spoken length (<=500 characters) before TTS synthesis.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Basic Streamlit Web Chatbot & RAG Integration (Priority: P1)

As a vocational training learner who has completed CLI-based RAG lessons (Stages 1–8), I want to
first build a plain Streamlit web chatbot (Stage 9) to learn browser chat state—experiencing its
lack of private document knowledge—and then connect it to the RAG pipeline (Stage 10), so I
follow a clear "Practice → Limitation → Improvement" loop without UI + RAG overload.

**Why this priority**: Separating basic Streamlit chat mechanics (`st.chat_message`, session
history) from RAG retrieval prevents cognitive overload and establishes the web UI foundation for
Stages 11–16.

**Independent Test**: Run Stage 9 to verify multi-turn 2-way LLM chat in the browser, then run
Stage 10 to verify grounded PDF RAG answers with source attribution and out-of-scope refusals.

**Acceptance Scenarios**:

1. **Given** the Stage 9 basic web chatbot, **When** a learner submits a prompt, **Then** the web
   UI preserves chat history across turns and demonstrates that the ungrounded web bot cannot
   answer private document questions.
2. **Given** the Stage 10 Streamlit RAG chatbot wired to a pre-indexed knowledge base, **When**
   a learner asks an in-scope or out-of-scope question, **Then** the interface renders grounded
   Korean answers with source attribution (or explicitly refuses out-of-scope queries).

---

### User Story 2 - Dynamic Web Document Upload, Category Storage, and Multi-Format Upgrade (Priority: P2)

As a learner building a practical document assistant, I want a three-step progression: (Stage 11)
session-isolated browser upload—experiencing that uploads vanish on refresh and cannot be
organized—(Stage 12) creating persistent document categories/collections to store and query
documents by topic, and (Stage 13) upgrading ingestion to support `.txt`, `.md`, `.html`, `.pdf`,
`.pptx`, and `.xlsx`, so I master dynamic ingestion, organization, and heterogeneous parsing one
step at a time.

**Why this priority**: Isolating session upload, persistent category management, and six
format-specific parsers into distinct steps keeps each stage focused and debuggable.

**Independent Test**: Upload a sample file in Stage 11 to verify session-isolated indexing; create
a category and add documents in Stage 12 to verify persistent category-scoped retrieval; and
upload one file of each format (`.txt`, `.md`, `.html`, `.pdf`, `.pptx`, `.xlsx`) in Stage 13 to
verify metadata-tagged chunk extraction and graceful handling of `.ppt`/malformed files.

**Acceptance Scenarios**:

1. **Given** the Stage 11 session-isolated upload web app, **When** a learner uploads a supported
   document and registers it, **Then** the app reports the indexed chunk count in Korean and answers
   questions strictly from the current session's uploaded document.
2. **Given** the Stage 12 category-based persistent RAG app, **When** a learner creates or selects a
   document category/collection and adds documents to it, **Then** the documents persist across
   reloads and queries can be scoped to the selected category.
3. **Given** the Stage 13 multi-format upgrade with `.txt`, `.md`, `.html`, `.pdf`, `.pptx`, and
   `.xlsx` files, **When** registered, **Then** each format is parsed into metadata-tagged chunks,
   while legacy `.ppt` or corrupted uploads trigger a clear Korean notice without crashing.

---

### User Story 3 - English Wine Wiki Cross-Lingual RAG & Food-Photo Vision Sommelier (Priority: P3)

As a learner combining multilingual embeddings and Vision with RAG, I want to first collect real
English Wikipedia wine articles and experience Korean-to-English cross-lingual retrieval
(Stage 14)—seeing the friction of typing dish descriptions manually—and then add food-photo
Vision analysis (`qwen/qwen3.8-27b` primary / `gemma4:e4b` fallback) in Stage 15 to recommend
matching wines automatically.

**Why this priority**: Separating English Wine Wiki ingestion and cross-lingual retrieval from
multimodal Vision image handling lets learners verify cross-lingual `BAAI/bge-m3` matching first.

**Independent Test**: Run Stage 14 to collect/index English Wine Wiki data and query in Korean;
then run Stage 15 with a real food photo to verify dish analysis and grounded wine pairing.

**Acceptance Scenarios**:

1. **Given** English Wine Wiki articles collected and indexed in Stage 14, **When** a learner
   submits a Korean food/wine query, **Then** the retriever finds relevant English Wine Wiki
   passages and generates a grounded Korean answer.
2. **Given** the Stage 15 multimodal web chatbot with an uploaded food photo, **When** submitted,
   **Then** Vision analyzes the dish, retrieves matching English Wine Wiki entries, and recommends
   pairings in Korean.

---

### User Story 4 - Local Korean TTS Basics, Voice Chatbot, and Voice-Enabled RAG (Priority: P4)

As a learner building an accessible voice AI assistant on classroom hardware (Windows 10, i7-4770,
16GB RAM, GTX 960 2GB VRAM) and Ubuntu 26.10 (N100), I want a three-step TTS progression:
(Stage 16) standalone local Korean TTS audio synthesis—seeing it lacks conversational AI—(Stage 17)
connecting local TTS with an auto-voice toggle to the plain Streamlit chatbot—seeing it lacks
document knowledge—and (Stage 18) integrating local TTS into the RAG web chatbot (supporting
category document RAG and Wine Sommelier pairing), so audio, chat, and RAG issues are isolated
step by step.

**Why this priority**: Separating standalone CPU TTS synthesis, plain voice chat, and full voice
RAG makes cross-platform troubleshooting and cognitive pacing much easier for beginners.

**Independent Test**: Run Stage 16 to synthesize a valid local Korean `.wav` file on CPU; run Stage
17 to hear spoken LLM replies in a plain web chat; and run Stage 18 to receive grounded RAG
answers (document or Wine Sommelier) with inline playable Korean audio.

**Acceptance Scenarios**:

1. **Given** the Stage 16 standalone TTS script, **When** executed on CPU (Windows 10 or Ubuntu),
   **Then** it synthesizes natural Korean speech into a playable audio file without paid cloud TTS
   APIs and handles empty/punctuation-only text gracefully.
2. **Given** the Stage 17 voice-enabled basic web chatbot with auto-voice enabled, **When** a
   learner sends a message, **Then** the web UI displays the 2-way LLM text reply alongside an
   inline audio player (and skips synthesis when the auto-voice toggle is turned off).
3. **Given** the Stage 18 voice-enabled RAG web chatbot, **When** a learner queries a registered
   document category or Wine Wiki pairing, **Then** the web UI displays the grounded Korean answer
   with source attribution and playable local TTS audio.

---

### Edge Cases

- What happens when a trainee runs Stages 9–18 on Windows 10 (i7-4770, 16GB RAM, GTX 960 2GB VRAM)
  versus Ubuntu 26.10 (N100)? All new modules MUST run on CPU (or within 2GB VRAM) without
  requiring Linux-only build tools or >2GB GPU memory, and path handling MUST be OS-agnostic.
- What happens when a user uploads a legacy binary `.ppt` file versus `.pptx`, or an empty/corrupt
  document? The multi-format parser MUST handle `.pptx` natively and provide a clear Korean
  guidance message if a legacy `.ppt` or unreadable file cannot be parsed directly.
- What happens when Wine Wiki source collection faces network unavailability during classroom
  labs? The collection/ingestion workflow MUST support saving fetched Wine Wiki data locally so
  subsequent indexing and RAG labs run reliably offline or on restricted classroom networks.
- What happens when local TTS model assets are not yet downloaded on first run? The TTS stage
  MUST clearly inform the learner in Korean about first-time model caching and handle synthesis
  failures gracefully without breaking text chat output.
- What happens when a learner uploads a non-food image (e.g., screenshot, landscape, or object)
  to the Food-Photo Vision Sommelier? The Vision step MUST detect that the image does not depict
  food or drink and return a polite Korean refusal asking for a food photo instead of fabricating
  a wine pairing.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The curriculum MUST extend Stages 1–8 with ten progressive, numbered stages
  following a "Practice → Experience Limitation → Improved Practice" loop: (Stage 9) Basic
  Streamlit Web Chatbot, (Stage 10) Streamlit RAG Chatbot, (Stage 11) Session-Isolated Web
  Document-Upload RAG Chatbot, (Stage 12) Category/Collection-Based Persistent Document RAG,
  (Stage 13) Multi-Format Document Ingestion RAG (`.txt`, `.md`, `.html`, `.pdf`, `.pptx`/`.ppt`
  guidance, `.xlsx`), (Stage 14) English Wine Wiki Collection & Cross-Lingual RAG, (Stage 15)
  Food-Photo Vision + Wine Wiki RAG Sommelier, (Stage 16) Local Korean TTS Basics, (Stage 17)
  Voice-Enabled Basic Web Chatbot, and (Stage 18) Voice-Enabled RAG Web Chatbot (supporting
  document/category RAG and Wine Sommelier).
- **FR-002**: Each new stage MUST preserve gradual difficulty pacing—introducing one major new
  capability per stage—and maintain `[이전 단계]` / `[이번 단계]` / `[다음 단계]` Korean
  pedagogical headers (highlighting the limitation bridged by the next stage) and plain-Korean
  inline comments per project governance.
- **FR-003**: Stages 9–18 MUST reuse the existing test-verified 2-way LLM fallback architecture
  (cloud Groq primary with local Ollama `gemma4:e4b` fallback on missing key or `429` rate limits)
  and support 2-way Vision inputs (`qwen/qwen3.8-27b` primary with `gemma4:e4b` fallback) for
  Stage 15 and Stage 18 (when the explicit sidebar mode selector is set to Wine Sommelier,
  supporting both text queries and food-photo uploads alongside Category Document RAG mode).
- **FR-004**: Stage 11 MUST isolate uploaded documents per web session, while Stage 12 and Stage 13
  MUST allow learners to create/select named categories (collections), add uploaded documents into
  those categories persistently (replacing any existing chunks with the same filename within that
  category for idempotent re-uploads), inspect chunking/registration counts, and query strictly
  against the selected category with source attribution and out-of-scope refusal.
- **FR-005**: Stage 13 MUST parse `.txt`, `.md`, `.html`, `.pdf`, `.pptx`, and `.xlsx` into
  normalized document chunks with source filename and format metadata, guiding legacy `.ppt`
  uploads to re-save as `.pptx` and handling unsupported or corrupted files gracefully in Korean
  without crashing the session.
- **FR-006**: Stage 14 MUST include both a pre-fetched local snapshot of real English Wikipedia wine/food-pairing articles (for immediate offline classroom and test execution) and a reproducible Wikipedia API collection script so learners can re-fetch or expand the local dataset, demonstrating cross-lingual semantic retrieval (Korean food queries matching English Wine Wiki entries), which Stage 15 extends with food-image Vision analysis (resizing oversized images for token/memory efficiency) to recommend wine pairings in Korean.
- **FR-007**: Stage 16 (standalone), Stage 17 (voice-enabled basic web chatbot), and Stage 18
  (voice-enabled RAG web chatbot with an auto-voice toggle defaulting ON) MUST synthesize Korean
  text into playable audio using a **local, CPU-friendly** TTS engine that produces natural Korean
  speech and runs cleanly on both Windows 10 (i7-4770 / 16GB / GTX 960 2GB) and Ubuntu 26.10
  (N100). Before synthesis, the TTS helper MUST strip Markdown formatting, URLs, and source
  citation brackets and truncate at sentence boundaries to a safe spoken length (<=500 characters)
  while preserving the full formatted response in the chat UI.
- **FR-008**: Reusable parsing, category/collection storage, Wine Wiki ingestion, Vision message
  formatting, and TTS synthesis helpers MUST be organized into modular helper files and verified
  test-first with automated tests using real local fixtures (no mocks or hardcoded outputs in lab
  code).
- **FR-009**: The Korean learner roadmap (`README.md`) MUST be updated to document Stages 9–18,
  cross-platform setup notes (Windows 10 & Ubuntu), and launch commands.

### Key Entities

- **UploadedDocument**: A user-provided file submitted through the web UI, characterized by
  filename, detected format extension, raw bytes/path, and parse status.
- **MultiFormatChunk**: A normalized text chunk extracted from heterogeneous formats (`txt`, `md`,
  `html`, `pdf`, `pptx`, `xlsx`), preserving source filename, format, and location metadata.
- **WineWikiEntry**: A real wine knowledge record collected from Wine Wiki sources, containing wine
  name, style/varietal, tasting/pairing notes, and source URL/title.
- **FoodPairingRequest**: A multimodal user query combining an uploaded food image and optional
  Korean prompt text for Vision analysis and Wine Wiki retrieval.
- **SynthesizedSpeech**: A local Korean TTS audio output generated from a chatbot answer,
  characterized by sample rate, audio waveform/bytes, and duration.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of the ten progressive expansion stages (Stages 9–18 following the
  Practice → Limitation → Improvement loop) are delivered as distinct, runnable sequential lessons.
- **SC-002**: Stage 12 supports persistent category creation and scoped retrieval, and Stage 13
  successfully extracts non-empty text chunks with source metadata from real sample files across
  all six core formats (`.txt`, `.md`, `.html`, `.pdf`, `.pptx`, `.xlsx`) while skipping malformed
  inputs without crashing.
- **SC-003**: Stage 14 retrieves relevant English Wine Wiki entries from Korean queries, and Stage 15
  produces grounded wine pairing recommendations when given a food image while refusing
  out-of-scope fabrication.
- **SC-004**: Stages 16–18 generate valid, non-empty Korean speech audio locally on CPU within
  interactive classroom response expectations (real-time factor < 1.0 on desktop CPU) on both
  Windows 10 and Ubuntu Linux.
- **SC-005**: 100% of new modular helper components pass test-first automated verification without
  mocks or hardcoded fake outputs in lab code.

## Assumptions

- Trainees have already completed Stages 1–8 in `27_RAG` as well as basic Ollama, structured
  output, and Vision concepts from the prior `21_LLM_API/ollama` module.
- Trainee lab PCs run **Windows 10** on **Intel i7-4770 / 16GB RAM / GTX 960 2GB VRAM**, while
  curriculum authoring runs on **Intel N100 / Ubuntu Desktop 26.10**; therefore all new dependencies
  MUST avoid >2GB VRAM requirements and avoid fragile Windows C++ build toolchains where pure
  Python or prebuilt ONNX wheels exist.
- Research indicates **Supertonic** (ONNX Runtime, ~99M parameters, native `ko` support without
  external G2P/MeCab Windows build issues) is a strong candidate for natural local Korean TTS on
  Windows 10 CPU; final TTS package and multi-format parser selections will be finalized in
  `/speckit-plan`.
