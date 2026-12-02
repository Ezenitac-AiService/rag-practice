# 27_RAG: 비전공 초급 개발자를 위한 8단계 RAG 실습 교안

이 저장소는 기존에 한 번에 완성형으로 제시되던 RAG(검색 증강 생성, Retrieval-Augmented Generation) 예제를 **초급 훈련생이 인지 부하 없이 한 단계씩 원리를 이해하고 조립할 수 있도록** 8단계 실습 과정으로 개편한 교안입니다.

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

  # 2) 전체 실습(1~18단계) 패키지 일괄 설치
  uv add python-dotenv langchain-groq langchain-ollama langchain-community langchain-huggingface langchain-chroma sentence-transformers faiss-cpu pymupdf pandas openpyxl streamlit python-pptx beautifulsoup4 requests pillow supertonic
  ```
  - *(선택) 단계별로 나눠 설치하려면*
    - **1~5단계**: `uv add python-dotenv langchain-groq langchain-ollama langchain-community langchain-huggingface langchain-chroma sentence-transformers`
    - **6~8단계**: `uv add faiss-cpu pymupdf pandas openpyxl`
    - **9~15단계**: `uv add streamlit python-pptx beautifulsoup4 requests pillow`
    - **16~18단계**: `uv add supertonic`
    - **테스트 도구**: `uv add --dev pytest`

### 2) 2-way LLM 설정 (클라우드 Groq + 로컬 Ollama 자동 폴백)
1단계·6단계·7단계·8단계는 **클라우드 Groq API를 우선 사용**하고, API 키가 없거나 **Groq 무료 등급 한도(분당/일일 요청·토큰 제한, HTTP 429)**를 초과하면 **로컬 Ollama(`gemma4:e4b`)로 자동 전환**됩니다.
*(2~5단계는 외부 LLM API 없이도 로컬 PC에서 100% 실행됩니다.)*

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

## 2. 8단계 학습 로드맵

| 단계 | 파일명 | 핵심 개념 | LLM 필요 여부 | 실행 명령 |
| --- | --- | --- | --- | --- |
| **1단계** | `01_settings_and_llm.py` | 환경 점검 & LLM 단독 질문 ("왜 RAG가 필요한가?") | 선택 (2-way 인라인) | `uv run python 01_settings_and_llm.py` |
| **2단계** | `02_chunking.py` | PDF 문서 로딩 & 겹침(Overlap) 청킹 | 불필요 (로컬) | `uv run python 02_chunking.py` |
| **3단계** | `03_embedding.py` | 텍스트를 1,024차원 숫자 벡터로 변환 (`BAAI/bge-m3`) | 불필요 (로컬) | `uv run python 03_embedding.py` |
| **4단계** | `04_similarity.py` | 정규화 벡터 내적(`numpy`) 기반 코사인 유사도 순위 계산 | 불필요 (로컬) | `uv run python 04_similarity.py` |
| **5단계** | `05_vector_db.py` | `FAISS` 벡터 DB 생성·저장 및 Top-k 검색 | 불필요 (로컬) | `uv run python 05_vector_db.py` |
| **6단계** | `06_tabular_rag.py` | **캡스톤 1**: 엑셀(`car_prices.xlsx`) 표 데이터 RAG + 범위 밖 질문 거절 | 필요 (2-way 공용 모듈) | `uv run python 06_tabular_rag.py` |
| **7단계** | `07_pdf_rag.py` | **캡스톤 2**: 기본 PDF(`PyMuPDFLoader`) + `Chroma` 대화형 Q&A | 필요 (2-way 공용 모듈) | `uv run python 07_pdf_rag.py` |
| **8단계** | `08_modern_pdf_rag.py` | **최신 트렌드 개선**: `PyMuPDF 2.x (to_markdown)` 마크다운 변환 + 헤더 기반 구조 청킹 | 필요 (2-way 공용 모듈) | `uv run python 08_modern_pdf_rag.py` |
| **9단계** | `09_streamlit_chatbot.py` | **웹 챗봇 기초**: Streamlit 세션 상태(`st.chat_message`) 기반 멀티턴 웹 챗봇 (RAG 미연결) | 필요 (2-way 공용 모듈) | `uv run streamlit run 09_streamlit_chatbot.py` |
| **10단계** | `10_streamlit_rag_chatbot.py` | **웹 RAG 통합**: 사전 색인된 `Chroma` PDF 저장소 + 출처 표기 + 범위 밖 거절 | 필요 (2-way 공용 모듈) | `uv run streamlit run 10_streamlit_rag_chatbot.py` |
| **11단계** | `11_web_doc_upload_rag.py` | **세션 문서 업로드 RAG**: 브라우저 업로드 문서의 세션 전용 `FAISS` 색인·질의 | 필요 (2-way 공용 모듈) | `uv run streamlit run 11_web_doc_upload_rag.py` |
| **12단계** | `12_category_rag_chatbot.py` | **카테고리 영구 RAG**: `Chroma` 영구 카테고리 생성·중복 파일명 교체·범위 제한 검색 | 필요 (2-way 공용 모듈) | `uv run streamlit run 12_category_rag_chatbot.py` |
| **13단계** | `13_multiformat_rag_chatbot.py` | **다중 문서 형식 RAG**: `.txt`, `.md`, `.html`, `.pdf`, `.pptx`, `.xlsx` 통합 파싱 (`.ppt` 안내) | 필요 (2-way 공용 모듈) | `uv run streamlit run 13_multiformat_rag_chatbot.py` |
| **14단계** | `14_wine_wiki_rag.py` | **Wine Wiki 교차언어 RAG**: 영문 Wikipedia 와인 문서 수집·로컬 스냅샷 + 한→영 검색 | 필요 (2-way 공용 모듈) | `uv run streamlit run 14_wine_wiki_rag.py` |
| **15단계** | `15_wine_sommelier_vision_rag.py` | **음식 사진 와인 소믈리에**: 2-way Vision(`qwen/qwen3.8-27b` / `gemma4:e4b`) + 비음식 거절 | 필요 (2-way Vision/LLM) | `uv run streamlit run 15_wine_sommelier_vision_rag.py` |
| **16a단계** | `16a_local_korean_tts_base.py` | **로컬 한국어 TTS 기초 (Base)**: 단일 파일 최소 구조(`input` 문장 → `.wav` 저장) | 불필요 (로컬 CPU) | `uv run python 16a_local_korean_tts_base.py` |
| **16b단계** | `16b_local_korean_tts.py` | **로컬 한국어 TTS 모듈화**: `tts_service` 전처리·캐싱·예외 처리·RTF 측정 | 불필요 (로컬 CPU) | `uv run python 16b_local_korean_tts.py` |
| **17단계** | `17_voice_chatbot.py` | **음성 지원 기본 웹 챗봇**: 자동 음성 토글(기본 ON) + 인라인 오디오 플레이어 | 필요 (2-way + 로컬 TTS) | `uv run streamlit run 17_voice_chatbot.py` |
| **18단계** | `18_voice_rag_chatbot.py` | **최종 통합 음성 RAG**: 카테고리 문서 RAG / 와인 소믈리에 모드 전환 + 음성 합성 | 필요 (2-way + 로컬 TTS) | `uv run streamlit run 18_voice_rag_chatbot.py` |

### 실행 환경 안내 (Windows 10 & Ubuntu)
- **공통 하드웨어 기준**: Windows 10 (i7-4770 / 16GB RAM / GTX 960 2GB VRAM) 및 Ubuntu 26.10 (N100 CPU) 환경에서 C++ 빌드 도구나 2GB 초과 GPU VRAM 없이 CPU 기반으로 동작하도록 구성되었습니다.
- **Vision 폴백 모델**: `.env`에 `GROQ_VISION_MODEL=qwen/qwen3.8-27b`(기본값)를 사용하며, 키 미설정·429 한도 초과 시 로컬 Ollama `gemma4:e4b`로 자동 전환됩니다.
- **로컬 한국어 TTS 캐시**: 16~18단계 최초 실행 시 `Supertonic` ONNX 모델(~400MB)이 `~/.cache/supertonic3/`에 1회 자동 저장됩니다.

---

## 3. 공용 헬퍼 모듈 및 자동화 테스트

6~18단계에서 공통으로 사용하는 2-way LLM/Vision 폴백, 다중 포맷 파서, 영구 카테고리 저장소, Wine Wiki 수집기, 로컬 한국어 TTS 유틸리티는 `rag_helpers/` 패키지에 분리되어 있으며, `pytest`로 검증됩니다.

```bash
uv run pytest -m "not integration"
```
