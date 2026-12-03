# 44. HTML 웹 문서 파싱 기초

실습 파일: `44_html_parser_base.py`, 사용 자료:
`data/samples/sample.html`

```mermaid
flowchart LR
    A["sample.html"] --> B["BeautifulSoup html.parser"]
    B --> C["script/style 태그 decompose() 제거"]
    C --> D["순수 본문 텍스트 추출"]
```

## 앞 단계에서 이어받는 것

[43. 일반 텍스트(.txt) · 마크다운(.md) 파싱 기초][r1]에 이어, 이번에는
HTML 태그와 `<script>`/`<style>` 코드를 걷어내고 본문 글자만
추출하는 방법을 익힙니다.

## 단계별 실습

```bash
uv run python 44_html_parser_base.py
```

**다음 교안:** [45. PPT/PPTX 발표자료 파싱 기초](45_PPT_PPTX_발표자료_파싱기초.md)

[r1]: 43_텍스트_마크다운_파싱기초.md
