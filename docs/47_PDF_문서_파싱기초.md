# 47. PDF 문서 파싱 기초

실습 파일: `47_pdf_parser_base.py`, 사용 자료:
`전자정부웹사이트UIUX가이드라인.pdf`

```mermaid
flowchart LR
    A["PDF 파일"] --> B["with pymupdf.open(pdf_path)"]
    B --> C["페이지 텍스트(get_text) 추출"]
    C --> D["총 페이지 수 및 1쪽 미리보기"]
```

## 앞 단계에서 이어받는 것

[46. 엑셀 XLSX 표 파싱 기초][r1]에 이어, 마지막 확장자 기초로
`PyMuPDF`를 사용해 PDF 파일의 페이지 수와 본문 텍스트를 단독으로
추출해 본 뒤 [48. 다중 포맷 카테고리 RAG 챗봇](48_다중포맷_카테고리_RAG_챗봇.md)으로
통합합니다.

## 단계별 실습

```bash
uv run python 47_pdf_parser_base.py
```

**다음 교안:** [48. 다중 포맷 카테고리 RAG 챗봇](48_다중포맷_카테고리_RAG_챗봇.md)

[r1]: 46_엑셀_XLSX_표파싱기초.md
