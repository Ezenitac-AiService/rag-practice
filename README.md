# 27_RAG: 6대분류 · 31단계 RAG & 멀티모달 AI 실습 교안

비전공 초급 개발자가 인지 부하 없이 **`기초(Base) → 응용(Applied) →
모듈화(Modular)`** 순서로 RAG(검색 증강 생성), 웹 챗봇, 다중 문서 포맷
파싱, 교차언어 검색, 멀티모달 Vision, 로컬 한국어 TTS까지 단계별로
조립할 수 있도록 구성한 2자리 단계(`11`~`64`) 실습 저장소입니다.

> 상세한 Windows 10 / Ubuntu 설치 및 환경 점검 절차는 [**00. 설치와
> 환경 점검 교안**][r1]을 참고하세요.

---

## 1. 빠른 시작 (Quick Start)

### 1) 파이썬 패키지 설치 (`uv`, Python 3.12+)
- **저장소를 클론한 경우**:
  ```bash
  uv sync
  ```
- **빈 폴더부터 직접 프로젝트를 초기화하는 경우**:
  ```bash
  uv init 27_RAG --python 3.12
  cd 27_RAG
  uv add python-dotenv langchain-groq langchain-ollama \
    langchain-community langchain-huggingface langchain-chroma \
    sentence-transformers faiss-cpu pymupdf pandas openpyxl streamlit \
    python-pptx beautifulsoup4 requests pillow supertonic
  ```
  - *(선택) 테스트 도구*: `uv add --dev pytest`

### 2) 환경 변수 (`.env`) 및 2-way LLM / Vision 설정
LLM·Vision 호출 단계(`11`, `21~23`, `32~34`, `42`, `44`, `52~54`,
`63~64`)는 **Groq 클라우드 우선 → 키 미설정·429 한도 초과 시 로컬
Ollama 자동 폴백**으로 동작합니다. *(나머지 단계 `12~15`, `31`, `41`,
`43`, `51`, `61~62`는 외부 API 없이 로컬 실행됩니다.)*

- **`GROQ_API_KEY`** — 기본값: `""` / 설명: Groq API 키 (미설정 시
  `auto` 모드에서 즉시 Ollama로 폴백)
- **`LLM_PROVIDER`** — 기본값: `auto` / 설명: `auto`, `groq`, `ollama`
  중 선택
- **`GROQ_MODEL`** — 기본값: `openai/gpt-oss-120b` / 설명: 텍스트
  RAG용 Groq 기본 모델
- **`GROQ_VISION_MODEL`** — 기본값: `qwen/qwen3.8-27b` / 설명: 이미지
  분석용 Groq Vision 모델 (`53`, `54`, `64`)
- **`OLLAMA_MODEL`** — 기본값: `gemma4:e4b` / 설명: 로컬 텍스트 LLM
  폴백 및 `53` Vision 기초 폴백 모델
- **`OLLAMA_VISION_MODEL`** — 기본값: `gemma4:e4b` / 설명: `54`, `64`
  웹 앱용 로컬 Vision 폴백 모델

로컬 폴백 사용 시 Ollama 설치 후 모델을 내려받습니다.
```bash
ollama pull gemma4:e4b
```

---

## 2. 작업 폴더 구조 안내

- **`11_*.py` ~ `64_*.py`** — 구분: 실습 코드 / 설명: 6대분류 · 31단계
  실습 스크립트
- **[docs/](docs/00_설치와_환경점검.md)** — 구분: 교안 문서 / 설명:
  `00` 설치 가이드 + `11`~`64` 1:1 단계별 수업 교안 + 품질 운영가이드 (총 33개)
- **`rag_helpers/`** — 구분: 공용 모듈 / 설명: `llm_provider.py`,
  `rag_utils.py`, `rag_eval.py`, `category_store.py`, `document_parsers.py`,
  `wine_wiki.py`, `tts_service.py`
- **`tests/`** — 구분: 자동화 테스트 / 설명: `rag_helpers/`·교안·RAG Triad
  오프라인 검증 테스트 (`88`개, `live_llm` 1개 별도)
- **`data/samples/`** — 구분: 동봉 샘플 / 설명: `43`~`45`·`53` 기초 실습용
  기본 샘플 (`sample.txt`, `sample.md`, `sample.html`, `sample.pptx`,
  `sample_food.jpg`)
- **`data/wine_wiki_articles.json`** — 구분: 동봉 데이터 / 설명:
  `51`·`52`·`54`·`64`에서 재사용하는 영문 Wikipedia 와인 스냅샷 (40개
  문서)
- **`car_prices.xlsx`, `전자정부웹사이트UIUX가이드라인.pdf`** — 구분:
  원본 자료 / 설명: `12`·`15`·`21`~`24`·`33`·`46`~`47` 실습용 기본 문서
- **`backup/`** — 구분: 참고 보관 / 설명: 개편 이전 원본
  예제(`01_settings.py`, `02_RAG.py`, `03_PDF_RAG.py`) 보관
- **`faiss_car_prices/`, `chroma_db*`, `outputs/`** — 구분: 런타임
  생성 / 설명: 실습 실행 시 자동 생성되는 벡터 DB 및 `.wav` 음성 출력
  폴더 (`.gitignore` 관리)

---

## 3. 6대분류 · 31단계 학습 로드맵 (`11`~`64`)

### 10: RAG 핵심 기초
- **11단계 (기초)** [교안](docs/11_환경설정과_LLM단독호출.md) —
  ``11_settings_and_llm.py``
  실행: `uv run python 11_settings_and_llm.py`
- **12단계 (기초)** [교안](docs/12_문서로딩과_청킹.md) —
  ``12_chunking.py``
  실행: `uv run python 12_chunking.py`
- **13단계 (기초)** [교안](docs/13_임베딩_벡터변환.md) —
  ``13_embedding.py``
  실행: `uv run python 13_embedding.py`
- **14단계 (기초)** [교안](docs/14_코사인유사도_계산.md) —
  ``14_similarity.py``
  실행: `uv run python 14_similarity.py`
- **15단계 (기초)** [교안](docs/15_FAISS_벡터DB.md) —
  ``15_vector_db.py``
  실행: `uv run python 15_vector_db.py`
### 20: 도메인 RAG
- **21단계 (응용/모듈)** [교안](docs/21_엑셀표_RAG.md) —
  ``21_tabular_rag.py``
  실행: `uv run python 21_tabular_rag.py`
- **22단계 (응용/모듈)** [교안](docs/22_기본_PDF_RAG.md) —
  ``22_pdf_rag.py``
  실행: `uv run python 22_pdf_rag.py`
- **23단계 (기초(Base))** [교안](docs/23_마크다운_PDF_변환기초.md) —
  ``23_markdown_pdf_base.py``
  실행: `uv run python 23_markdown_pdf_base.py`
- **24단계 (응용/모듈)** [교안][r2] — ``24_modern_pdf_rag.py``
  실행: `uv run python 24_modern_pdf_rag.py`
- **25단계 (기초(Base))** [교안](docs/25_OCR_스캔문서_텍스트추출.md) —
  ``25_ocr_pdf_base.py``
  실행: `uv run python 25_ocr_pdf_base.py`
### 30: 웹 챗봇 → RAG
- **31단계 (기초(Base))** [교안][r3] — ``31_streamlit_ui_base.py``
  실행: `uv run streamlit run 31_streamlit_ui_base.py`
- **32단계 (응용/모듈)** [교안][r4] — ``32_streamlit_chatbot.py``
  실행: `uv run streamlit run 32_streamlit_chatbot.py`
- **33단계 (응용/모듈)** [교안][r5] —
  ``33_streamlit_rag_chatbot.py``
  실행: `uv run streamlit run 33_streamlit_rag_chatbot.py`
- **34단계 (기초(Base))**
  [교안](docs/34_Streamlit_파일업로드_저장기초.md) —
  ``34_streamlit_file_upload_base.py``
  실행: `uv run streamlit run 34_streamlit_file_upload_base.py`
- **35단계 (응용/모듈)** [교안](docs/35_세션_문서업로드_RAG.md) —
  ``35_web_doc_upload_rag.py``
  실행: `uv run streamlit run 35_web_doc_upload_rag.py`
### 40: 카테고리 & 다중 포맷
- **41단계 (기초(Base))**
  [교안](docs/41_영구_카테고리_컬렉션_기초.md) —
  ``41_category_store_base.py``
  실행: `uv run python 41_category_store_base.py`
- **42단계 (응용/모듈)** [교안](docs/42_카테고리_영구_RAG_챗봇.md)
  — ``42_category_rag_chatbot.py``
  실행: `uv run streamlit run 42_category_rag_chatbot.py`
- **43단계 (기초(Base))**
  [교안](docs/43_텍스트_마크다운_파싱기초.md) —
  ``43_txt_md_parser_base.py``
  실행: `uv run python 43_txt_md_parser_base.py`
- **44단계 (기초(Base))**
  [교안](docs/44_HTML_웹문서_파싱기초.md) —
  ``44_html_parser_base.py``
  실행: `uv run python 44_html_parser_base.py`
- **45단계 (기초(Base))**
  [교안](docs/45_PPT_PPTX_발표자료_파싱기초.md) —
  ``45_pptx_parser_base.py``
  실행: `uv run python 45_pptx_parser_base.py`
- **46단계 (기초(Base))**
  [교안](docs/46_엑셀_XLSX_표파싱기초.md) —
  ``46_xlsx_parser_base.py``
  실행: `uv run python 46_xlsx_parser_base.py`
- **47단계 (기초(Base))**
  [교안](docs/47_PDF_문서_파싱기초.md) —
  ``47_pdf_parser_base.py``
  실행: `uv run python 47_pdf_parser_base.py`
- **48단계 (기초(Base))**
  [교안](docs/48_스캔_PDF_OCR_파싱기초.md) —
  ``48_ocr_pdf_parser_base.py``
  실행: `uv run python 48_ocr_pdf_parser_base.py`
- **49단계 (응용/모듈)** [교안][r6] —
  ``49_multiformat_rag_chatbot.py``
  실행: `uv run streamlit run 49_multiformat_rag_chatbot.py`
### 50: 교차언어 & Vision
- **51단계 (기초(Base))**
  [교안](docs/51_영문위키_교차언어_기초.md) — ``51_wine_wiki_base.py``
  실행: `uv run python 51_wine_wiki_base.py`
- **52단계 (응용/모듈)** [교안][r7] — ``52_wine_wiki_rag.py``
  실행: `uv run streamlit run 52_wine_wiki_rag.py`
- **53단계 (기초(Base))** [교안](docs/53_멀티모달_Vision_기초.md)
  — ``53_vision_base.py``
  실행: `uv run python 53_vision_base.py`
- **54단계 (응용/모듈)** [교안][r8] —
  ``54_wine_sommelier_vision_rag.py``
  실행: `uv run streamlit run 54_wine_sommelier_vision_rag.py`
### 60: 로컬 TTS & 음성 AI
- **61단계 (기초(Base))** [교안](docs/61_로컬_한국어_TTS_기초.md)
  — ``61_local_korean_tts_base.py``
  실행: `uv run python 61_local_korean_tts_base.py`
- **62단계 (모듈화)** [교안](docs/62_로컬_한국어_TTS_모듈화.md) —
  ``62_local_korean_tts.py``
  실행: `uv run python 62_local_korean_tts.py`
- **63단계 (응용/모듈)** [교안](docs/63_음성지원_기본_웹챗봇.md) —
  ``63_voice_chatbot.py``
  실행: `uv run streamlit run 63_voice_chatbot.py`
- **64단계 (최종 통합)** [교안](docs/64_음성지원_통합_RAG_챗봇.md)
  — ``64_voice_rag_chatbot.py``
  실행: `uv run streamlit run 64_voice_rag_chatbot.py`

---

## 4. 실행 유의사항 및 검증

- **하드웨어 기준**: Windows 10 (`i7-4770` / `16GB RAM` / `GTX 960 2GB
  VRAM`) 및 Ubuntu 26.10 (`N100 CPU`)에서 C++ 빌드 도구나 대용량 VRAM
  없이 CPU 기반으로 동작합니다.
- **최초 모델 다운로드**: `BAAI/bge-m3`(~2.2GB,
  `~/.cache/huggingface/`)와 `Supertonic` ONNX(~400MB,
  `~/.cache/supertonic3/`)는 최초 실행 시 1회 자동 저장됩니다.
- **포맷·이미지·음성 안내**: Groq Vision Base64 전송은 **4MB 이하**로
  자동 리사이징되며, 구형 `.ppt`는 `.pptx` 변환 안내를 출력합니다.
  `61`단계는 Windows(`winsound`) 및 Ubuntu(`aplay`) 기본 기능으로 바로
  재생합니다.
- **문법 및 자동화 테스트**:
  ```bash
  # 전체 31개 실습 스크립트 문법 확인
  uv run python -m py_compile [1-6][0-9]_*.py

  # 오프라인 검증 테스트 88개 실행 (실시간 LLM 테스트는 -m live_llm)
  uv run pytest -m "not live_llm" -v
  ```

[r1]: docs/00_설치와_환경점검.md
[r2]: docs/24_현대적_마크다운_PDF_RAG.md
[r3]: docs/31_Streamlit_웹UI_기초.md
[r4]: docs/32_Streamlit_기본_웹챗봇.md
[r5]: docs/33_Streamlit_PDF_RAG_챗봇.md
[r6]: docs/49_다중포맷_카테고리_RAG_챗봇.md
[r7]: docs/52_WineWiki_교차언어_웹RAG.md
[r8]: docs/54_음식사진_와인소믈리에_RAG.md
