# 22. 기본 PDF RAG (Chroma 대화형 Q&A)

실습 파일: `22_pdf_rag.py`, 사용 자료:
`전자정부웹사이트UIUX가이드라인.pdf`

```mermaid
flowchart LR
    A["원본 PDF (전자정부 UI/UX 가이드라인)"] --> B["PyMuPDFLoader 일반 텍스트 추출"]
    B --> C["겹침 청킹 및 Chroma DB 영구 저장 (./chroma_db)"]
    D["터미널 대화형 질문"] --> E["유사 청크 검색 + 2-way LLM"]
    C --> E
    E --> F["답변 및 페이지 출처 출력"]
```

## 앞 단계에서 이어받는 것

[21. 엑셀 표 데이터 RAG][r1]에서 표 데이터 RAG를 완성했습니다. 이제
실제 긴 비정형 PDF 문서를 **Chroma DB**에 영구 저장하고 터미널 대화형
Q&A를 구현합니다.

## 학습 목표

- `PyMuPDFLoader` + `RecursiveCharacterTextSplitter`로 PDF를 청킹하고
  `./chroma_db`에 저장한다.
- 터미널에서 반복 질문을 입력받아 출처(페이지)와 함께 답변을 생성한다.

## 사전 준비

- `.env` 설정 (또는 로컬 Ollama 실행)

## 개념 설명

```text
PDF ─▶ PyMuPDFLoader ─▶ 겹침 청킹 ─▶ Chroma(./chroma_db)
  ─▶ 대화형 질문 루프 ─▶ 답변 + 출처
```

- **Chroma DB**: 폴더 경로(`persist_directory`)를 지정하면 자동으로
  디스크에 영구 저장되는 벡터 DB입니다.

## 단계별 실습

```bash
uv run python 22_pdf_rag.py
```

- **Chroma 생성**: `./chroma_db` 폴더 생성 확인
- **대화형 Q&A**: 가이드라인 관련 질문 입력 시 근거 페이지와 함께 답변
  출력 확인
- **종료**: `exit` 또는 `quit` 입력으로 정상 종료 확인

## 이번 단계의 한계 → 다음 단계

- **일반 텍스트 추출은 제목·표·목록 계층 구조가 무너짐**: 마크다운
  변환 + 헤더 기반 구조 청킹으로 품질 업그레이드

**다음 교안:** [23. 마크다운 PDF 변환 및 헤더 청킹 기초](23_마크다운_PDF_변환기초.md)

## 확인 문제와 응용 과제

1. 표나 제목이 많은 페이지를 질문했을 때 기본 추출 방식의 한계가
   드러나는지 확인해 보자.

## 문제 해결

- **기존 `./chroma_db`가 꼬였을 때**: `./chroma_db` 폴더를 삭제하고
  `22_pdf_rag.py`를 재실행
- **`langchain-community` 경고 출력 시**: 일부 환경에서
  `PyMuPDFLoader` 관련 `DeprecationWarning`이 보일 수 있으나 답변과
  `[참고 출처]` 페이지 출력은 정상 동작합니다.

[r1]: 21_엑셀표_RAG.md
