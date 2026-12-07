# 25. OCR 스캔 문서 텍스트 추출 기초

실습 파일: `25_ocr_pdf_base.py`

```mermaid
flowchart LR
    A["스캔 PDF / 이미지 페이지"] --> B["일반 get_text() 시도 (0자 빈 결과)"]
    B --> C["PyMuPDF get_pixmap() PNG 변환"]
    C --> D["RapidOCR 로컬 문자 인식"]
    D --> E["추출된 텍스트 확인 (RAG 입력 가능)"]
```

## 앞 단계에서 이어받는 것

[24. 현대적 마크다운 PDF RAG][r1]에서는 이미 글자 데이터가 들어 있는
디지털 PDF를 대상으로 `use_ocr=False` 옵션을 사용했습니다. 이번 단계에서는
글자 대신 그림만 들어 있는 **스캔 PDF**에서 `RapidOCR`로 글자를 읽는
원리를 익힙니다.

## 학습 목표

- 스캔 PDF 페이지에서 일반 `get_text()`가 빈 문자열을 반환하는 이유를
  확인한다.
- `RapidOCR`를 사용해 별도 OS 프로그램 설치 없이 로컬 CPU에서 이미지 속
  텍스트를 추출한다.

## 사전 준비

- 별도 API 키나 외부 프로그램(`tesseract` 등) 불필요 (`rapidocr-onnxruntime`
  내장)

## 개념 설명

```text
이미지형 PDF ─▶ page.get_pixmap() ─▶ PNG 바이트
  ─▶ RapidOCR() ─▶ [좌표, 인식 텍스트, 신뢰도]
```

- **OCR (광학 문자 인식)**: 종이를 스캔한 사진처럼 글자가 그림 픽셀로만
  저장된 문서에서 글자를 판독해 문자열로 되살리는 기술입니다.

## 단계별 실습

```bash
uv run python 25_ocr_pdf_base.py
```

- **생성·저장 확인**: A4 크기의 이미지형 PDF가
  `outputs/scanned_sample.pdf`에 저장되고 실제 이미지 객체가
  포함되었는지 확인
- **대조 확인**: 일반 `get_text()` 결과 길이가 `0자`로 나오는지 확인
- **OCR 결과 확인**: `RapidOCR`이 인식한 텍스트 줄, 신뢰도(`score`),
  원본 텍스트 완전 일치 여부(`True`)가 출력되는지 확인

## 이번 단계의 한계 → 다음 단계

- **터미널(CLI)에서만 실행되어 웹 화면으로 질문하기 어려움**: 브라우저
  기반 Streamlit 웹 채팅 UI 기초 학습

**다음 교안:** [31. Streamlit 웹 UI 기초](31_Streamlit_웹UI_기초.md)

## 확인 문제와 응용 과제

1. `get_pixmap(dpi=150)`의 `dpi`를 `72`와 `200`으로 바꾸면 OCR 인식
   정확도와 실행 속도가 어떻게 달라지는지 비교해 보자.
2. 실제 스캔 영수증이나 안내문 이미지를 `RapidOCR`에 넣어 인식 결과를
   확인해 보자.

[r1]: 24_현대적_마크다운_PDF_RAG.md
