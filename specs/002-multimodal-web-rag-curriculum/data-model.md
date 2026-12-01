# Data Model: Web, Multimodal, and Voice RAG Curriculum Expansion

**Feature**: `002-multimodal-web-rag-curriculum` | **Date**: 2026-12-01

## 1. UploadedDocument

Represents a user-uploaded file submitted via Streamlit (`st.file_uploader`) or local fixture path.

| Field | Type | Constraints / Rules |
| --- | --- | --- |
| `filename` | `str` | Non-empty original filename (e.g., `"menu.xlsx"`) |
| `extension` | `str` | Lowercase extension including dot (e.g., `".pptx"`) |
| `raw_bytes` | `bytes` | Non-empty byte payload; empty files return a Korean parse error |

**Validation & Error Rules**:
- Supported extensions: `.txt`, `.md`, `.html`, `.pdf`, `.pptx`, `.xlsx`.
- Legacy `.ppt`: Rejected gracefully with Korean guidance to re-save as `.pptx`.
- Unsupported or corrupted files: Raise/return structured parse error in Korean without crashing the Streamlit session.

## 2. MultiFormatChunk (LangChain `Document` Metadata)

Normalized text chunk stored in session or persistent Chroma collections.

| Metadata Key | Type | Description |
| --- | --- | --- |
| `source` | `str` | Original filename (`UploadedDocument.filename`) |
| `file_format` | `str` | Normalized format tag (`"txt"`, `"md"`, `"html"`, `"pdf"`, `"pptx"`, `"xlsx"`) |
| `category` | `str` | Category/collection name (Stages 12–13, 18; `"session"` in Stage 11) |
| `location` | `str` | Format-specific locator (e.g., `"page 3"`, `"slide 2"`, `"sheet: Menu"`, `"h1 > h2"`, or `"full"`) |

## 3. CategoryCollection

Logical named knowledge base stored persistently in Chroma (`chroma_db_categories/`).

| Field | Type | Rules |
| --- | --- | --- |
| `name` | `str` | Non-empty trimmed category label; mapped to a safe Chroma collection identifier |
| `document_count` | `int` | Count of indexed chunks in the collection |
| `sources` | `list[str]` | Distinct `source` filenames currently indexed in the category |

**State Transitions**:
- **Create / Select**: Creating an existing category name selects it without error.
- **Idempotent Re-upload**: Adding chunks for `filename` deletes any existing chunks in that category where `metadata["source"] == filename` before inserting the new chunks.

## 4. WineWikiEntry (`data/wine_wiki_articles.json`)

Real English Wikipedia wine and food-pairing article record.

| Field | Type | Description |
| --- | --- | --- |
| `title` | `str` | Wikipedia article title (e.g., `"Cabernet Sauvignon"`, `"Wine and food matching"`) |
| `url` | `str` | Canonical English Wikipedia URL (`https://en.wikipedia.org/wiki/...`) |
| `extract` | `str` | Plain-text article extract (`explaintext=1`) |
| `fetched_at` | `str` | ISO-8601 UTC timestamp when fetched from Wikipedia API |

## 5. FoodPairingRequest & VisionAnalysisResult

Multimodal food-photo analysis input and structured output for Stages 15 & 18.

| Field | Type | Description |
| --- | --- | --- |
| `image_bytes` | `bytes` | Raw uploaded image bytes (`.png`, `.jpg`, `.jpeg`, `.webp`) |
| `user_prompt` | `str` | Optional Korean user question/preference |
| `is_food` | `bool` | Whether the Vision model confirms the image depicts food or drink |
| `dish_summary` | `str` | Korean + English dish description used for Wine Wiki retrieval (empty if `is_food=False`) |

**State Rule**:
- If `is_food` is `False`, Stage 15/18 MUST skip Wine Wiki pairing recommendation and return a polite Korean refusal asking for a food photo.

## 6. SynthesizedSpeech

Output of the local Korean TTS service (`rag_helpers/tts_service.py`).

| Field | Type | Description |
| --- | --- | --- |
| `sanitized_text` | `str` | Plain Korean text after stripping Markdown, URLs, citations, and truncating at sentence boundary <=500 chars |
| `wav_bytes` | `bytes` | Valid RIFF/WAVE PCM audio bytes (44.1kHz, 16-bit mono) |
| `sample_rate` | `int` | Audio sample rate in Hz (default `44100`) |
| `duration_seconds` | `float` | Synthesized audio duration in seconds |
