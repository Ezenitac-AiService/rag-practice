# 24. 현대적 마크다운 PDF RAG

실습 파일: `24_modern_pdf_rag.py`, 사용 자료:
`전자정부웹사이트UIUX가이드라인.pdf`

```mermaid
flowchart LR
    A["원본 PDF"] --> B["PyMuPDF 2.x 마크다운 변환 (제목/표 구조 보존)"]
    B --> C["헤더 기반 분할 (MarkdownHeaderTextSplitter)"]
    C --> D["Chroma DB 저장 (./chroma_db_modern)"]
    D --> E["장/절 출처가 살아 있는 고품질 Q&A"]
```

## 앞 단계에서 이어받는 것

[23. 마크다운 PDF 변환 기초](23_마크다운_PDF_변환기초.md)에서 `PyMuPDF 2.x`
마크다운 변환과 헤더 기반 청킹을 익혔습니다. 이제 이를 영구 `Chroma`
저장소(`./chroma_db_modern`)와 2-way LLM RAG에 연결합니다.

## 학습 목표

- `doc.to_markdown()`으로 PDF의 제목(`#`, `##`)·목록·표 구조를
  보존한다.
- `MarkdownHeaderTextSplitter`로 장/절 메타데이터를 유지한 채
  `./chroma_db_modern`에 저장한다.

## 사전 준비

- `.env` 설정 (또는 로컬 Ollama 실행)

## 개념 설명

```text
PDF ─▶ PyMuPDF 2.x (to_markdown) ─▶ 마크다운 헤더 분할(#, ##, ###)
  ─▶ Chroma(./chroma_db_modern)
```

- **구조 인식 청킹**: 글자 수로만 자르지 않고 마크다운 제목 경계(`#`,
  `##`)를 기준으로 나누어 문맥과 출처 계층을 함께 보존합니다.

## 단계별 실습

```bash
uv run python 24_modern_pdf_rag.py
```

| 확인 | 방법 |
| --- | --- |
| 표·메타데이터 비교 | 표 포함 페이지의 22단계 일반 텍스트 vs 24단계 마크다운 표(`| ... |`) 및 `h1`/`h2`/`h3` 메타데이터 출력 확인 |
| 마크다운 저장 | `./chroma_db_modern` 생성 확인 |
| 품질 비교 | 22단계와 같은 질문을 던졌을 때 문맥 정리 품질 비교 |

## 이번 단계의 한계 → 다음 단계

- **글자 데이터가 없는 스캔 PDF에서는 텍스트가 비어 나옴**: `RapidOCR`로
  이미지 속 글자를 읽는 OCR 기초 학습

**다음 교안:** [25. OCR 스캔 문서 텍스트 추출 기초](25_OCR_스캔문서_텍스트추출.md)

## 확인 문제와 응용 과제

1. `rag_helpers/rag_utils.py`의 `split_markdown_with_headers`가 어떤
   메타데이터를 남기는지 확인해 보자.

## 문제 해결

- **`to_markdown` 관련 오류**: `pyproject.toml`의 `pymupdf>=2.0`
  버전이 설치되어 있는지 `uv sync`로 확인
- **`RapidOCR` 및 지원 종료 경고**: 텍스트 기반 PDF이므로 코드 내부에서
  `use_ocr=False` 및 `pymupdf` 직접 로딩을 적용해 별도 OCR 패키지
  설치나 경고 없이 깔끔하게 실행됩니다.

[r1]: 22_기본_PDF_RAG.md
