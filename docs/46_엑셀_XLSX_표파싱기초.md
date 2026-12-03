# 46. 엑셀 XLSX 표 파싱 기초

실습 파일: `46_xlsx_parser_base.py`, 사용 자료: `car_prices.xlsx`

```mermaid
flowchart LR
    A["car_prices.xlsx"] --> B["openpyxl.load_workbook(data_only=True)"]
    B --> C["ws.iter_rows(values_only=True)"]
    C --> D["행 단위 파이프(|) 문자열 출력"]
```

## 앞 단계에서 이어받는 것

[45. PPT/PPTX 발표자료 파싱 기초][r1]에 이어, 이번에는 `openpyxl`의
`data_only=True` 옵션으로 엑셀 수식이 아닌 실제 계산된 셀 값을
행 단위로 읽는 원리를 익힙니다.

## 단계별 실습

```bash
uv run python 46_xlsx_parser_base.py
```

**다음 교안:** [47. PDF 문서 파싱 기초](47_PDF_문서_파싱기초.md)

[r1]: 45_PPT_PPTX_발표자료_파싱기초.md
