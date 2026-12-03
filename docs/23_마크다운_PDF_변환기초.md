# 23. 마크다운 PDF 변환 및 헤더 청킹 기초

실습 파일: `23_markdown_pdf_base.py`, 사용 자료:
`전자정부웹사이트UIUX가이드라인.pdf`

```mermaid
flowchart LR
    A["원본 PDF"] --> B["PyMuPDF 2.x to_markdown (use_ocr=False)"]
    B --> C["제목/표 마크다운 구조 추출"]
    C --> D["헤더 기준 청킹 (split_markdown_with_headers)"]
    D --> E["h1/h2/h3 메타데이터 확인 (Chroma/LLM 없음)"]
```

## 앞 단계에서 이어받는 것

[22. 기본 PDF RAG][r1]에서는 `PyPDFLoader`로 PDF를 일반 텍스트로
추출했습니다. 이제 [24. 현대적 마크다운 PDF RAG](24_현대적_마크다운_PDF_RAG.md)에
들어가기 전에, 벡터 DB나 LLM 없이 **마크다운 변환과 헤더 기반 청킹만**
단독으로 확인합니다.

## 학습 목표

- `pdf_doc.to_markdown(page_chunks=True, use_ocr=False)`로 제목(`#`)과
  표(`| ... |`) 구조를 보존해 추출한다.
- `split_markdown_with_headers()`가 청크마다 `h1`/`h2`/`h3` 메타데이터를
  자동으로 붙여 주는 원리를 확인한다.

## 사전 준비

- 별도 API 키나 임베딩 모델 불필요 (오프라인 단독 실행 가능)

## 개념 설명

```text
PDF ─▶ to_markdown(use_ocr=False) ─▶ 마크다운 문자열(#, ##, |)
  ─▶ split_markdown_with_headers ─▶ h1/h2/h3 메타데이터 포함 청크
```

- **왜 먼저 마크다운으로 바꿀까?**: 일반 텍스트 추출은 제목과 본문을
  구분하지 못하지만, 마크다운은 `#` 기호로 장/절 경계를 보존합니다.

## 단계별 실습

```bash
uv run python 23_markdown_pdf_base.py
```

- **페이지·청크 수 확인**: 변환된 유효 페이지 수와 생성된 구조 청크 수
  확인
- **메타데이터 확인**: 샘플 청크에 `h1`/`h2`/`h3` 계층 제목이 기록되는지
  확인

## 이번 단계의 한계 → 다음 단계

- **터미널에서 분할 결과만 확인하고 아직 벡터 DB에 저장·질의하지 않음**:
  구조 청크를 영구 `Chroma` 저장소에 넣어 고품질 PDF RAG 완성

**다음 교안:** [24. 현대적 마크다운 PDF RAG](24_현대적_마크다운_PDF_RAG.md)

## 확인 문제와 응용 과제

1. `chunk_size=700`을 `400`이나 `1000`으로 바꾸면 생성되는 청크 수가
   어떻게 달라지는지 실행해 보자.
2. `use_ocr=False` 옵션을 빼면 어떤 안내/동작 차이가 생기는지 확인해
   보자.

[r1]: 22_기본_PDF_RAG.md
