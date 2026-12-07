# 49. 다중 포맷 카테고리 RAG 챗봇

실습 파일: `49_multiformat_rag_chatbot.py`, 사용 자료: `data/samples/`
등 6종 포맷

```mermaid
flowchart LR
    A["다중 포맷 파일 업로드 (6종 지원)"] --> B["parse_uploaded_bytes 통합 파서 (43~48단계)"]
    B --> C["CategoryVectorStore 영구 저장 (42단계)"]
    D["질문 입력"] --> E["카테고리 검색 + 2-way LLM"]
    C --> E
    E --> F["출처 포함 답변 (미지원 포맷 안전 안내)"]
```

## 앞 단계에서 이어받는 것

[48. 스캔 PDF OCR 파싱 기초][r1]까지 확장자별·스캔 PDF 파싱 원리를
익힌 뒤, 이를 `rag_helpers/document_parsers.py`(`parse_uploaded_bytes`)로
통합해 `42`단계 카테고리 웹 RAG에 연결합니다.

## 학습 목표

- `.txt`, `.md`, `.html`, `.pdf`, `.pptx`, `.xlsx` 파일을 한 화면에서
  업로드하고 통합 검색한다.
- 텍스트가 비어 있는 이미지형 PDF 페이지는 48단계의 로컬 `RapidOCR`로
  자동 폴백해 추출한다.
- `.ppt` 구형 파일이나 손상된 파일 업로드 시 앱이 죽지 않고 친절한
  한국어 안내를 출력함을 확인한다.

## 사전 준비

- `.env` 설정 (또는 로컬 Ollama 실행)

## 개념 설명

```text
브라우저 업로드(6종 포맷) ─▶ parse_uploaded_bytes
  ─▶ CategoryVectorStore ─▶ 2-way LLM 답변
```

## 단계별 실습

```bash
uv run streamlit run 49_multiformat_rag_chatbot.py
```

- **PPTX 검색**: `data/samples/sample.pptx` 업로드 후 발표자 노트 내용
  질문 시 답하는지 확인
- **예외 안내**: 빈 파일이나 `.ppt` 확장자 파일 업로드 시 앱 중단 없이
  안내가 뜨는지 확인

## 이번 단계의 한계 → 다음 단계

- **빈 PDF 페이지 OCR 폴백의 한계**: 49단계는 아직 53단계 Vision LLM
  실습 전 단계이므로 비어 있는 PDF 페이지에 로컬 `RapidOCR` 폴백만
  연결했습니다. 한국어 스캔 문서나 이미지형 표·도표는 5장의
  `53_vision_base.py`(Vision LLM)에서 다루는 멀티모달 방식으로
  확장하는 것을 권장합니다.
- **사용자가 직접 가진 문서만 검색 가능**: 외부 영문 Wikipedia 지식을
  수집해 한국어로 검색하는 교차언어 RAG

**다음 교안:** [51. 영문 위키 & 교차언어 검색 기초](51_영문위키_교차언어_기초.md)

## 확인 문제와 응용 과제

1. `data/samples/`의 `.md`, `.html`, `.pptx` 파일을 한 카테고리에 모두
   넣고 통합 질문을 던져 보자.

## 문제 해결

- **`.ppt` 파일이 열리지 않음**: 구형 바이너리 포맷이므로
  PowerPoint에서 `.pptx`로 다시 저장 후 업로드

[r1]: 48_스캔_PDF_OCR_파싱기초.md
