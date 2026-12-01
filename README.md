# 27_RAG: 비전공 초급 개발자를 위한 8단계 RAG 실습 교안

이 저장소는 기존에 한 번에 완성형으로 제시되던 RAG(검색 증강 생성, Retrieval-Augmented Generation) 예제를 **초급 훈련생이 인지 부하 없이 한 단계씩 원리를 이해하고 조립할 수 있도록** 8단계 실습 과정으로 개편한 교안입니다.

> 기존 원본 파일(`01_settings.py`, `02_RAG.py`, `03_PDF_RAG.py`)과 기존 생성 DB 폴더(`faiss_car_prices/`, `chroma_db/`)는 비교 참고용으로 `backup/` 폴더에 보관되어 있습니다.

---

## 1. 사전 준비 (환경 설정)

### 1) 파이썬 패키지 설치 (`uv` 사용)
```bash
uv sync
```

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

---

## 3. 공용 헬퍼 모듈 및 자동화 테스트

6~8단계에서 공통으로 사용하는 2-way LLM 폴백 로직과 청킹/포매팅 유틸리티는 `rag_helpers/` 패키지에 분리되어 있으며, `pytest` 단위·경계·기록 응답 재사용(Recorded Replay) 테스트로 검증됩니다.

```bash
uv run pytest
```
