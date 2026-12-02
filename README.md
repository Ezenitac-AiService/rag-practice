# 27_RAG: 비전공 초급 개발자를 위한 6대분류 · 24단계 RAG & 멀티모달 AI 실습 교안

이 저장소는 RAG(검색 증강 생성)부터 Streamlit 웹 챗봇, 다중 문서 포맷 파싱, 교차언어 검색, 멀티모달 Vision, 로컬 한국어 TTS까지 **초급 훈련생이 인지 부하 없이 `기초(Base) → 응용(Applied) → 모듈화(Modular)` 순서로 한 단계씩 원리를 이해하고 조립할 수 있도록** 6개 주제별 2자리 단계(`11`~`64`)로 구성한 교안입니다.

> 기존 원본 파일(`01_settings.py`, `02_RAG.py`, `03_PDF_RAG.py`)과 기존 생성 DB 폴더(`faiss_car_prices/`, `chroma_db/`)는 비교 참고용으로 `backup/` 폴더에 보관되어 있습니다.

---

## 1. 사전 준비 (환경 설정)

### 1) 파이썬 패키지 설치 (`uv` 사용)
- **이미 `pyproject.toml`이 있는 저장소를 클론한 경우**:
  ```bash
  uv sync
  ```
- **빈 폴더부터 직접 프로젝트를 초기화해 설치하는 경우**:
  ```bash
  # 1) 프로젝트 초기화 (Python 3.12 고정)
  uv init 27_RAG --python 3.12
  cd 27_RAG

  # 2) 전체 실습(11~64단계) 패키지 일괄 설치
  uv add python-dotenv langchain-groq langchain-ollama langchain-community langchain-huggingface langchain-chroma sentence-transformers faiss-cpu pymupdf pandas openpyxl streamlit python-pptx beautifulsoup4 requests pillow supertonic
  ```
  - *(선택) 대분류별로 나눠 설치하려면*
    - **10번대 (11~15)**: `uv add python-dotenv langchain-groq langchain-ollama langchain-community langchain-huggingface langchain-chroma sentence-transformers faiss-cpu pymupdf`
    - **20번대 (21~23)**: `uv add pandas openpyxl`
    - **30~50번대 (31~54)**: `uv add streamlit python-pptx beautifulsoup4 requests pillow`
    - **60번대 (61~64)**: `uv add supertonic`
    - **테스트 도구**: `uv add --dev pytest`

### 2) 2-way LLM 설정 (클라우드 Groq + 로컬 Ollama 자동 폴백)
LLM/Vision을 호출하는 단계(`11`, `21~23`, `32~34`, `42`, `44`, `52~54`, `63~64`)는 **클라우드 Groq API를 우선 사용**하고, API 키가 없거나 **Groq 무료 등급 한도(HTTP 429)**를 초과하면 **로컬 Ollama(`gemma4:e4b`)로 자동 전환**됩니다.
*(12~15단계, 31단계, 41·43단계, 51단계, 61~62단계는 외부 LLM API 없이 로컬 PC에서 실행됩니다.)*

- **클라우드 Groq API 사용 시**: 프로젝트 루트의 `.env` 파일에 발급받은 키를 입력합니다.
  ```env
  GROQ_API_KEY=여기에_본인_API_키_입력
  LLM_PROVIDER=auto
  ```
- **로컬 Ollama 폴백 사용 시**: Ollama 설치 후 아래 명령으로 모델을 내려받습니다.
  ```bash
  ollama pull gemma4:e4b
  ```
  - 필요 시 `.env`에서 `LLM_PROVIDER=ollama` 또는 `OLLAMA_MODEL=원하는모델태그`로 직접 지정할 수 있습니다.

---

## 2. 6대분류 · 24단계 학습 로드맵 (`11`~`64`)

| 대분류 | 단계 | 파일명 | 핵심 개념 (`기초 → 응용 → 모듈화`) | 실행 명령 |
| --- | --- | --- | --- | --- |
| **10: RAG 핵심 기초** | **11** | `11_settings_and_llm.py` | **기초**: 환경 점검 & 2-way LLM 인라인 호출 ("왜 RAG가 필요한가?") | `uv run python 11_settings_and_llm.py` |
| | **12** | `12_chunking.py` | **기초**: PDF 문서 로딩 & 겹침(Overlap) 청킹 | `uv run python 12_chunking.py` |
| | **13** | `13_embedding.py` | **기초**: 텍스트를 1,024차원 숫자 벡터로 변환 (`BAAI/bge-m3`) | `uv run python 13_embedding.py` |
| | **14** | `14_similarity.py` | **기초**: 정규화 벡터 내적(`numpy`) 기반 코사인 유사도 계산 | `uv run python 14_similarity.py` |
| | **15** | `15_vector_db.py` | **기초**: `FAISS` 벡터 DB 저장 및 Top-k 검색 | `uv run python 15_vector_db.py` |
| **20: 도메인 RAG** | **21** | `21_tabular_rag.py` | **응용**: 엑셀(`car_prices.xlsx`) 표 데이터 RAG + 범위 밖 거절 | `uv run python 21_tabular_rag.py` |
| | **22** | `22_pdf_rag.py` | **응용**: 기본 PDF(`PyMuPDFLoader`) + `Chroma` 대화형 Q&A | `uv run python 22_pdf_rag.py` |
| | **23** | `23_modern_pdf_rag.py` | **개선**: `PyMuPDF 2.x (to_markdown)` + 헤더 기반 구조 청킹 | `uv run python 23_modern_pdf_rag.py` |
| **30: 웹 챗봇 → RAG** | **31** | `31_streamlit_ui_base.py` | **기초 (Base)**: LLM/RAG 없는 `st.session_state` 웹 채팅 UI 기초 | `uv run streamlit run 31_streamlit_ui_base.py` |
| | **32** | `32_streamlit_chatbot.py` | **응용**: 웹 채팅 UI + 2-way LLM 멀티턴 챗봇 | `uv run streamlit run 32_streamlit_chatbot.py` |
| | **33** | `33_streamlit_rag_chatbot.py` | **응용**: 사전 색인된 `Chroma` PDF 저장소 + 출처 표기 RAG | `uv run streamlit run 33_streamlit_rag_chatbot.py` |
| | **34** | `34_web_doc_upload_rag.py` | **응용**: 브라우저 업로드 문서 세션 전용 `FAISS` RAG | `uv run streamlit run 34_web_doc_upload_rag.py` |
| **40: 카테고리 & 다중 포맷** | **41** | `41_category_store_base.py` | **기초 (Base)**: `Chroma` 컬렉션 분리·동일 파일 교체 (`chroma_db_category_base/`) | `uv run python 41_category_store_base.py` |
| | **42** | `42_category_rag_chatbot.py` | **모듈/응용**: `CategoryVectorStore` 기반 영구 카테고리 웹 RAG | `uv run streamlit run 42_category_rag_chatbot.py` |
| | **43** | `43_multiformat_parser_base.py` | **기초 (Base)**: `.txt`~`.pdf` 6종 직접 파싱 + `.ppt` 안내 (`data/samples/`) | `uv run python 43_multiformat_parser_base.py` |
| | **44** | `44_multiformat_rag_chatbot.py` | **모듈/응용**: `document_parsers` 통합 다중 포맷 카테고리 웹 RAG | `uv run streamlit run 44_multiformat_rag_chatbot.py` |
| **50: 교차언어 & Vision** | **51** | `51_wine_wiki_base.py` | **기초 (Base)**: 영문 위키 스냅샷 + 인메모리 `Chroma` 한→영 검색 | `uv run python 51_wine_wiki_base.py` |
| | **52** | `52_wine_wiki_rag.py` | **모듈/응용**: `wine_wiki` 기반 Wine Wiki 교차언어 웹 RAG | `uv run streamlit run 52_wine_wiki_rag.py` |
| | **53** | `53_vision_base.py` | **기초 (Base)**: Pillow 리사이징(≤4MB Base64) + 2-way Vision 단일 파일 | `uv run python 53_vision_base.py` |
| | **54** | `54_wine_sommelier_vision_rag.py` | **모듈/응용**: 음식 사진 Vision + Wine Wiki 소믈리에 웹 RAG | `uv run streamlit run 54_wine_sommelier_vision_rag.py` |
| **60: 로컬 TTS & 음성 AI** | **61** | `61_local_korean_tts_base.py` | **기초 (Base)**: 단일 파일 `input` 문장 → `.wav` 저장 및 OS 바로 재생 | `uv run python 61_local_korean_tts_base.py` |
| | **62** | `62_local_korean_tts.py` | **모듈화**: `tts_service` 전처리·캐싱·예외 처리·RTF 측정 | `uv run python 62_local_korean_tts.py` |
| | **63** | `63_voice_chatbot.py` | **응용**: 기본 웹 챗봇 + 자동 음성 토글(기본 ON) & 오디오 플레이어 | `uv run streamlit run 63_voice_chatbot.py` |
| | **64** | `64_voice_rag_chatbot.py` | **최종 통합**: 카테고리 문서 RAG / 와인 소믈리에 + 로컬 한국어 음성 | `uv run streamlit run 64_voice_rag_chatbot.py` |

### 실행 환경 안내 (Windows 10 & Ubuntu)
- **공통 하드웨어 기준**: Windows 10 (i7-4770 / 16GB RAM / GTX 960 2GB VRAM) 및 Ubuntu 26.10 (N100 CPU) 환경에서 C++ 빌드 도구나 2GB 초과 GPU VRAM 없이 CPU 기반으로 동작하도록 구성되었습니다.
- **Vision 폴백 모델**: `.env`에 `GROQ_VISION_MODEL=qwen/qwen3.8-27b`(기본값)를 사용하며, Base64 이미지는 4MB 이하로 리사이징 후 전송됩니다. 키 미설정·429 한도 초과 시 로컬 Ollama `gemma4:e4b`로 자동 전환됩니다.
- **로컬 한국어 TTS 캐시**: 61~64단계 최초 실행 시 `Supertonic` ONNX 모델(~400MB)이 `~/.cache/supertonic3/`에 1회 자동 저장됩니다.

---

## 3. 공용 헬퍼 모듈 및 자동화 테스트

응용·모듈화 단계(`21~23`, `32~34`, `42`, `44`, `52`, `54`, `62~64`)에서 공통으로 사용하는 2-way LLM/Vision 폴백, 다중 포맷 파서, 영구 카테고리 저장소, Wine Wiki 수집기, 로컬 한국어 TTS 유틸리티는 `rag_helpers/` 패키지에 분리되어 있으며, `pytest`로 검증됩니다.

```bash
uv run pytest -v
```
