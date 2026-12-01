# Helper Module Contracts (`rag_helpers/`)

**Feature**: `002-multimodal-web-rag-curriculum` | **Date**: 2026-12-01

## 1. `rag_helpers/document_parsers.py`

```python
SUPPORTED_EXTENSIONS = {".txt", ".md", ".html", ".pdf", ".pptx", ".xlsx"}

@dataclass(frozen=True)
class ParseResult:
    filename: str
    file_format: str
    chunks: list[Document]
    error_message: str | None = None

def parse_uploaded_bytes(
    filename: str,
    raw_bytes: bytes,
    *,
    chunk_size: int = 700,
    chunk_overlap: int = 50,
) -> ParseResult:
    """Parse raw uploaded bytes into metadata-tagged Document chunks or a Korean error_message."""
```

- **Contract**:
  - `.ppt` returns `ParseResult(..., chunks=[], error_message="레거시 .ppt 형식은 직접 지원되지 않습니다. PowerPoint에서 .pptx로 다시 저장한 뒤 업로드해 주세요.")`.
  - Empty/corrupted/unsupported inputs return `chunks=[]` and a non-empty Korean `error_message` without raising uncaught exceptions.
  - Every returned `Document.metadata` includes `"source"`, `"file_format"`, and `"location"`.

## 2. `rag_helpers/category_store.py`

```python
def sanitize_collection_name(category_name: str) -> str:
    """Map an arbitrary Korean/English category name to a valid Chroma collection name."""

class CategoryVectorStore:
    def __init__(self, persist_directory: str | Path, embeddings: Embeddings) -> None: ...
    def list_categories(self) -> list[str]: ...
    def create_category(self, category_name: str) -> str: ...
    def upsert_document_chunks(self, category_name: str, filename: str, chunks: list[Document]) -> int: ...
    def query_category(self, category_name: str, query: str, *, k: int = 4) -> list[Document]: ...
    def get_category_stats(self, category_name: str) -> dict[str, Any]: ...
```

- **Contract**:
  - `upsert_document_chunks` deletes existing chunks with `source == filename` in `category_name` before adding new chunks (idempotent re-upload), returning the newly indexed chunk count.
  - Category metadata persists in `persist_directory` across restarts.

## 3. `rag_helpers/wine_wiki.py`

```python
DEFAULT_WINE_TOPICS: list[str]  # Curated English Wikipedia wine & pairing article titles

def fetch_wikipedia_articles(
    titles: list[str],
    *,
    timeout: int = 15,
) -> list[dict[str, str]]:
    """Fetch plain-text extracts from en.wikipedia.org/w/api.php with compliant User-Agent."""

def save_wine_wiki_snapshot(articles: list[dict[str, str]], output_path: str | Path) -> Path: ...
def load_wine_wiki_snapshot(snapshot_path: str | Path) -> list[dict[str, str]]: ...
def articles_to_documents(articles: list[dict[str, str]], *, chunk_size: int = 700, chunk_overlap: int = 50) -> list[Document]: ...
```

## 4. `rag_helpers/llm_provider.py` (Vision Extension)

```python
def prepare_image_data_uri(
    image_bytes: bytes,
    *,
    max_dimension: int = 1024,
) -> str:
    """Validate and resize image if larger than max_dimension, returning a JPEG base64 data URI."""

def invoke_vision_with_fallback(
    prompt_text: str,
    image_bytes: bytes,
    *,
    groq_api_key: str | None = None,
    groq_vision_model: str = "qwen/qwen3.8-27b",
    ollama_vision_model: str = "gemma4:e4b",
    provider_mode: str = "auto",
) -> LLMInvocationResult:
    """Invoke 2-way Vision (Groq primary, Ollama fallback) using LangChain HumanMessage."""
```

## 5. `rag_helpers/tts_service.py`

```python
MAX_TTS_CHARS = 500

def sanitize_text_for_tts(text: str, *, max_chars: int = MAX_TTS_CHARS) -> str:
    """Strip Markdown, URLs, and citation brackets, and truncate at sentence boundaries <= max_chars."""

def synthesize_korean_speech(
    text: str,
    *,
    voice_name: str = "M1",
    speed: float = 1.0,
    max_chars: int = MAX_TTS_CHARS,
) -> SynthesizedSpeech:
    """Synthesize Korean speech locally on CPU via Supertonic ONNX and return WAV bytes."""
```

- **Contract**:
  - Empty or punctuation-only input after sanitization raises `ValueError` with a clear Korean message (callers in Stages 17–18 skip audio gracefully without breaking chat text).
