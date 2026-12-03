# 45. PPT/PPTX 발표자료 파싱 기초

실습 파일: `45_pptx_parser_base.py`, 사용 자료:
`data/samples/sample.pptx`

```mermaid
flowchart LR
    A["발표자료 (.pptx / .ppt)"] --> B{".ppt 구형 여부 확인"}
    B -- ".ppt" --> C[".pptx 변환 안전 안내"]
    B -- ".pptx" --> D["슬라이드 본문 + 발표자 노트 추출"]
```

## 앞 단계에서 이어받는 것

[44. HTML 웹 문서 파싱 기초][r1]에 이어, 이번에는 PowerPoint
슬라이드 본문과 발표자 노트를 함께 읽고 구형 `.ppt`를 안전하게
거절·안내하는 방법을 익힙니다.

## 단계별 실습

```bash
uv run python 45_pptx_parser_base.py
```

**다음 교안:** [46. 엑셀 XLSX 표 파싱 기초](46_엑셀_XLSX_표파싱기초.md)

[r1]: 44_HTML_웹문서_파싱기초.md
