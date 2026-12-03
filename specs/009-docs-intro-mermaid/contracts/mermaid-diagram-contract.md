# Contract: Lesson Introduction Mermaid Diagram Format

**Feature**: `009-docs-intro-mermaid` | **Date**: 2026-12-03

## 1. Document Placement Contract

Every `docs/*.md` file (25 total: `00_*.md` and `11_*` through `64_*`) MUST match this top-of-file structure:

```markdown
# <Step>. <Lesson Title>

[Optional 1-3 top-level metadata lines, e.g. 실습 파일: ...]

```mermaid
<diagram_header>
    ...
```

## <First Section Heading>
```

- **No extra wrapper**: Do NOT insert an extra `##` subheading or text caption between the metadata line and the ` ```mermaid ` block, or between the closing ` ``` ` and the first `##` heading.
- **Exactly one introduction block**: There MUST be exactly one `mermaid` block before the first `##` heading.
- **Preservation**: All existing sections (`## 앞 단계에서 이어받는 것`, `## 학습 목표`, `## 개념 설명` including its ```` ```text ```` block, `## 단계별 실습`, etc.) MUST remain structurally intact.

## 2. Mermaid Syntax & Korean Safety Contract

1. **Top-level Fence**: Opening fence MUST be ` ```mermaid ` at column 0 (0-space indent); closing fence MUST be ` ``` ` at column 0.
2. **Supported Headers**: First non-empty line inside the fence MUST be one of:
   - `flowchart LR`
   - `flowchart TD`
   - `sequenceDiagram`
3. **Quoted Node & Edge Labels (Flowcharts)**:
   - Every node label containing spaces or punctuation MUST be wrapped in double quotes inside its shape delimiter: `A["표시 라벨 (설명)"]`, `B{"조건 분기?"}`, `C(["시작/종료"])`.
   - Every edge label containing spaces or punctuation MUST be wrapped in double quotes: `A -->|"조건 (예: 429)"| B`.
   - Literal double quotes inside quoted labels MUST use `#quot;` (never raw unescaped `"` or `\"`).
4. **No Raw HTML Tags**: Labels MUST NOT contain HTML tags such as `<br>`, `<br/>`, `<b>`, or `<strong>` inside Mermaid blocks.
5. **Conciseness**: Target `4` to `10` nodes/participants per diagram so it renders legibly on GitHub desktop and laptop viewports.
6. **GFM Compatibility**: The surrounding Markdown document MUST pass all existing checks in `tests/test_markdown_gfm.py`.
