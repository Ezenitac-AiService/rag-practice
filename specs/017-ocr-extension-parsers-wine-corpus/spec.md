# Feature Specification: Step 25 OCR Practice, Per-Extension CLI Parsers & Rich Pre-Collected Wine Corpus

**Feature Branch**: `017-ocr-extension-parsers-wine-corpus`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: User description: "24단계에 이어서 ocr을 사용하는 25단계 실습 추가. 41~ 단계에서, 추가된 ppt, pptx도 기본 실습 단계 세분화 -> 스트림릿을 사용하지 않고 다중 확장자 지원 파싱을 각 확장자별로 실습. 51~ 단계에서는 훈련생들의 실습 시간을 아끼기 위해 충분한 양의 위키 문서를 확보해놓기, 일반 위키디피아 말고도 와인 정보가 많이 있는 별개의 위키를 대상으로 해도 좋음"

## Clarifications

### Session 2026-12-03

- Q: 25단계 OCR 실습(`FR-001`)에서 실제 OCR 동작을 구현할 때 어떤 방식을 채택할까요? → A: 별도 OS 바이너리 없이 Windows/Linux에서 바로 동작하는 `rapidocr-onnxruntime` 패키지를 프로젝트 의존성에 추가해 이미지·스캔 PDF에서 실제 로컬 OCR 텍스트 추출을 실행한다.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Step 25 OCR-Enabled PDF & Image Text Extraction Practice (Priority: P1)

As a learner who has completed text-based PDF Markdown RAG (Step 24), I want a dedicated Step 25 practice showing how Optical Character Recognition (OCR) extracts text from scanned or image-based documents where plain PDF text extraction yields empty or incomplete results, so that I understand both when OCR is needed and how OCR-extracted text feeds into RAG.

**Why this priority**: Step 24 explicitly disables OCR (`use_ocr=False`) for clean digital PDFs; learners need a concrete follow-up step demonstrating real OCR behavior on image/scanned inputs without breaking Step 24.

**Independent Test**: Run the Step 25 OCR practice script offline against a real sample image or scanned PDF fixture and confirm Korean/English text is extracted cleanly and clearly contrasted with non-OCR extraction.

**Acceptance Scenarios**:

1. **Given** a sample image or image-containing document fixture, **When** a learner runs Step 25, **Then** the script performs real OCR extraction, displays the recognized text, and handles missing OCR engine dependencies gracefully with clear Korean installation/setup guidance if absent.

---

### User Story 2 - Per-Extension Non-Streamlit CLI Parsing Steps in Stage 4x (Priority: P2)

As a learner in Stage 4x preparing to build a multi-format RAG web app, I want dedicated non-Streamlit CLI practice scripts that isolate document parsing by file extension group—including `.ppt`/`.pptx` presentation parsing—so that I master each format's extraction mechanics independently before combining them in the web RAG chatbot.

**Why this priority**: Currently `43_multiformat_parser_base.py` packs 6 formats into a single script; separating per-extension CLI exercises reduces cognitive load and gives `.ppt`/`.pptx` dedicated focus.

**Independent Test**: Run each per-extension CLI parser script against real workspace fixtures (`data/samples/*`, `car_prices.xlsx`, sample PDF) and confirm each prints expected extracted text or clear `.ppt` conversion guidance.

**Acceptance Scenarios**:

1. **Given** Stage 4x per-extension CLI scripts (without Streamlit), **When** a learner runs each script individually, **Then** each script extracts and previews text for its target extension(s), and the `.ppt`/`.pptx` step clearly demonstrates slide body + speaker notes extraction alongside `.ppt` conversion guidance.

---

### User Story 3 - Expanded Pre-Collected Wine Knowledge Corpus for Stage 5x (Priority: P3)

As an instructor or learner starting Stages 51–54 and 64, I want a substantially richer pre-collected local Wine Wiki snapshot bundled in `data/` (covering grape varieties, major wine regions, tasting/pairing concepts, and styles), so that classroom exercises run immediately without waiting for slow live web collection while preserving optional live refresh.

**Why this priority**: Currently `data/wine_wiki_articles.json` holds only `12` articles; expanding it to a rich pre-collected corpus saves classroom time and improves retrieval diversity across wine pairing queries.

**Independent Test**: Load the bundled Wine Wiki snapshot offline, verify the expanded article count and non-empty extracts, and confirm cross-lingual Korean-to-English retrieval tests pass.

**Acceptance Scenarios**:

1. **Given** the updated local Wine Wiki snapshot in `data/`, **When** Stages 51–54 or offline retrieval tests run, **Then** they load the expanded corpus immediately without network delays and retrieve relevant wine pairing/region knowledge accurately.

---

### Edge Cases

- **Stage 4x Subdivision Numbering**: Stage 4x MUST subdivide CLI parsing into one dedicated non-Streamlit script per format: `43` (`.txt`/`.md`), `44` (`.html`), `45` (`.pptx`/`.ppt`), `46` (`.xlsx`), `47` (`.pdf`), followed by `48_multiformat_rag_chatbot.py` (renamed from `44_multiformat_rag_chatbot.py`), updating all companion `docs/*.md`, `README.md`, and tests accordingly.
- **Stage 5x Corpus Source Selection**: Stage 5x MUST expand `data/wine_wiki_articles.json` via open Wikimedia MediaWiki APIs (`35`–`45` articles covering grape varieties, regions, styles, tasting, and pairing), while also documenting a feasibility review of external dedicated wine wikis for potential future expansion.
- **OCR Engine Availability**: Step 25 MUST use a cross-platform local OCR package (`rapidocr-onnxruntime` bundled in project dependencies) so learners on both Windows and Linux execute real OCR extraction without separate OS binary installation.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The curriculum MUST add a Step 25 OCR practice script (`25_*.py`) and companion Korean lesson guide (`docs/25_*.md`) demonstrating real OCR extraction on image/scanned document input, positioned after Step 24 (`24_modern_pdf_rag.py`).
- **FR-002**: Stage 4x MUST subdivide multi-format document parsing into per-extension non-Streamlit CLI practice scripts (covering text/Markdown/HTML, PowerPoint `.pptx`/`.ppt`, Excel `.xlsx`, and PDF) with companion `docs/*.md` guides, updating `README.md` and downstream references consistently.
- **FR-003**: Stage 5x MUST bundle an expanded pre-collected Wine Wiki snapshot in `data/wine_wiki_articles.json` so learners can run Stages 51–54 and 64 immediately offline without waiting for live network scraping.
- **FR-004**: All new scripts MUST follow the `<= 79`-character beginner-friendly Korean commenting standard (`015`), and all new `docs/*.md` files MUST include intro Mermaid diagrams and pass GFM checks.
- **FR-005**: All existing and newly added automated tests (CLI output checks, GFM validation, RAG retrieval/groundedness, and strict bytecode compilation) MUST pass with zero regressions.

### Key Entities

- **OCR Extraction Practice (Step 25)**: Standalone CLI script demonstrating optical text recognition on image/scanned inputs and explaining OCR vs. native PDF text extraction.
- **Per-Extension CLI Parser Step (Stage 4x)**: Focused non-Streamlit script targeting one extension or format family with real sample fixtures.
- **Expanded Wine Knowledge Snapshot (Stage 5x)**: Pre-collected JSON snapshot of wine articles with titles, source URLs, extracts, and fetch timestamps.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Step 25 OCR script executes cleanly using the bundled local OCR engine and extracts recognizable text from a real scanned PDF/image fixture in offline CI.
- **SC-002**: `100%` of Stage 4x per-extension CLI parser scripts run without Streamlit and pass automated output checks on real sample files (`txt`, `md`, `html`, `pptx`, `ppt` guidance, `xlsx`, `pdf`).
- **SC-003**: `data/wine_wiki_articles.json` contains at least `35` rich pre-collected wine knowledge articles, loads offline in under `2` seconds, and passes cross-lingual retrieval gates (`Hit Rate@k == 1.0`, `Recall@k >= 0.8`).
- **SC-004**: `100%` of repository automated checks (`py_compile`, `<= 79`-char comments, GFM Markdown, and offline `pytest`) pass with `0` failures.

## Assumptions

- Classroom exercises prioritize reliable offline execution and reproducible open-license data (such as Wikimedia APIs) over brittle scraping of anti-bot-protected third-party sites.
