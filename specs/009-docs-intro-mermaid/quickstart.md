# Quickstart Validation Guide: Lesson Introduction Mermaid Diagrams

**Feature**: `009-docs-intro-mermaid` | **Date**: 2026-12-03  
**Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/spec.md) | **Contract**: [mermaid-diagram-contract.md](file:///home/silverwoods/DEV/CODE/python/27_RAG/specs/009-docs-intro-mermaid/contracts/mermaid-diagram-contract.md)

## Prerequisites

- Python 3.12+ managed via `uv` (`uv sync` already completed)
- Repository root: `/home/silverwoods/DEV/CODE/python/27_RAG`

## Validation Steps

### 1. Run Automated Markdown & Mermaid Verification (Offline)

Execute the test suite (which validates both existing GFM Korean Markdown rules and the new introduction Mermaid diagram contract across all 25 `docs/*.md` files):

```bash
uv run pytest tests/test_markdown_gfm.py -v
```

**Expected Outcome**:
- All tests in `tests/test_markdown_gfm.py` pass (`0` failures).
- Every `docs/*.md` file (25/25) has exactly one valid, properly positioned `mermaid` block before its first `##` heading, with quoted labels, supported diagram headers, and no HTML tags or unclosed fences.

### 2. Run Full Repository Test & Compile Regression Check

```bash
uv run python -W error -m py_compile [1-6][0-9]_*.py && uv run pytest -v
```

**Expected Outcome**:
- Zero compile warnings/errors across all 24 lab scripts.
- Full pytest suite passes (`51+` existing tests plus new Mermaid validation tests).

### 3. Visual Spot-Check on GitHub / Markdown Preview

1. Open representative lessons (`docs/00_설치와_환경점검.md`, `docs/11_환경설정과_LLM단독호출.md`, `docs/32_Streamlit_기본_웹챗봇.md`, `docs/64_음성지원_통합_RAG_챗봇.md`) in a Mermaid-capable Markdown previewer or on GitHub after push.
2. Confirm that each diagram renders cleanly as a graphic at the top of the page without Mermaid parse error banners, clipped labels, or broken `## 개념 설명` ASCII blocks.
