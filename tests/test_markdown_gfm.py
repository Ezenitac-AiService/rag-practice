"""GitHub Flavored Markdown (GFM) / CommonMark 한국어 렌더링 회귀 테스트."""

import re
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DOC_FILES = sorted((ROOT_DIR / "docs").glob("*.md"))
MARKDOWN_FILES = [ROOT_DIR / "README.md", *DOC_FILES]

SUPPORTED_MERMAID_HEADERS = ("flowchart LR", "flowchart TD", "sequenceDiagram")
HTML_TAG_RE = re.compile(r"<[/a-zA-Z][^>]*>")
# 플로우차트 노드/엣지 라벨에 공백·특수문자 포함 시 큰따옴표 누락 탐지 패턴
UNQUOTED_RECT_LABEL_RE = re.compile(r"\b[A-Za-z0-9_]+\[(?![\"\[])[^\]]*[\s()/:&][^\]]*\]")
UNQUOTED_DIAMOND_LABEL_RE = re.compile(r"\b[A-Za-z0-9_]+\{(?!\")[^}]*[\s()/:&][^}]*\}")
UNQUOTED_EDGE_LABEL_RE = re.compile(r"\|(?!\")[^|\n]*[\s()/:&][^|\n]*\|")

# 코드 펜스 시작/종료 패턴 (들여쓰기, 백틱/물결표 3개 이상)
FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
# 인라인 코드 스팬 제거용 패턴 (``...`` 또는 `...`)
INLINE_CODE_RE = re.compile(r"`+[^`]*`+")
# CommonMark 오른쪽 경계 실패 패턴: 문장부호 + ** + 한글/영숫자
PUNCT_BOLD_WORD_RE = re.compile(r"[^\s*][)\]\'\".,!?;:%~]\*\*(?=[가-힣A-Za-z0-9])")
# 중첩·다중 별표 패턴 (***, **** 등)
MULTI_ASTERISK_RE = re.compile(r"\*{3,}")


def _scan_markdown_file(path: Path) -> list[str]:
    """단일 마크다운 파일에서 CommonMark/GFM 한국어 렌더링 결함을 탐지한다."""
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()

    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_indent = 0
    fence_start_line = 0

    for line_no, line in enumerate(lines, start=1):
        fence_match = FENCE_RE.match(line)
        if fence_match:
            indent = len(fence_match.group(1))
            marker = fence_match.group(2)
            info = fence_match.group(3).strip()
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                fence_indent = indent
                fence_start_line = line_no
                continue
            if marker[0] == fence_char and len(marker) >= fence_len and not info:
                in_fence = False
                continue

        if in_fence:
            # 목록 내 들여쓴 코드 블록에서 비-들여쓰기 줄은 목록과 펜스를 조기 종료시켜 블록 역전을 유발함
            if fence_indent > 0 and line.strip():
                actual_indent = len(line) - len(line.lstrip(" "))
                if actual_indent < fence_indent:
                    errors.append(
                        f"L{line_no}: 들여쓴 코드 펜스(L{fence_start_line}, indent={fence_indent}) 내부 줄의 들여쓰기 부족 ({actual_indent} < {fence_indent})"
                    )
            continue

        # 인라인 코드(`...`) 내부의 *, **, *** 토큰은 오탐 방지를 위해 제거 후 검사
        sanitized = INLINE_CODE_RE.sub(" ", line)
        if MULTI_ASTERISK_RE.search(sanitized):
            errors.append(f"L{line_no}: 중첩·다중 별표(`*{{3,}}`) 사용: {line.strip()}")
        if PUNCT_BOLD_WORD_RE.search(sanitized):
            errors.append(
                f"L{line_no}: 문장부호+`**`+단어 CommonMark 경계 깨짐 (`<strong>` 사용 권장): {line.strip()}"
            )

    if in_fence:
        errors.append(f"L{fence_start_line}: 파일 끝까지 닫히지 않은 코드 펜스")

    return errors


def test_markdown_files_exist() -> None:
    """README.md와 docs/*.md 33개 교안·운영 가이드 파일이 모두 존재하는지 확인한다."""
    assert (ROOT_DIR / "README.md").is_file()
    assert len(DOC_FILES) == 33


def _validate_intro_mermaid(path: Path) -> list[str]:
    """단일 교안 문서(docs/*.md)의 도입부 Mermaid 도표 계약 준수 여부를 검증한다."""
    errors: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()

    # 첫 비어있지 않은 줄은 H1 제목이어야 함
    first_non_empty = next((ln for ln in lines if ln.strip()), "")
    if not first_non_empty.startswith("# "):
        errors.append("문서 시작이 `# ` H1 제목이 아님")
        return errors

    # 첫 `## ` 섹션 헤딩 위치 탐색
    first_h2_idx = next((i for i, ln in enumerate(lines) if ln.startswith("## ")), None)
    if first_h2_idx is None:
        errors.append("`## ` 섹션 헤딩을 찾을 수 없음")
        return errors

    intro_lines = lines[:first_h2_idx]
    mermaid_blocks: list[tuple[int, list[str]]] = []
    idx = 0
    while idx < len(intro_lines):
        line = intro_lines[idx]
        if line.strip().startswith("```mermaid"):
            if line != "```mermaid":
                errors.append(f"L{idx + 1}: 여는 펜스는 들여쓰기 없는 ` ```mermaid `여야 함")
            close_idx = None
            for j in range(idx + 1, len(intro_lines)):
                if intro_lines[j].strip() == "```":
                    if intro_lines[j] != "```":
                        errors.append(f"L{j + 1}: 닫는 펜스는 들여쓰기 없는 ` ``` `여야 함")
                    close_idx = j
                    break
            if close_idx is None:
                errors.append(f"L{idx + 1}: 첫 `## ` 헤딩 이전에 Mermaid 펜스가 닫히지 않음")
                break
            mermaid_blocks.append((idx + 1, intro_lines[idx + 1 : close_idx]))
            idx = close_idx + 1
            continue
        idx += 1

    if len(mermaid_blocks) != 1:
        errors.append(f"첫 `## ` 헤딩 이전에 도입부 `mermaid` 블록이 정확히 1개여야 함 (현재 {len(mermaid_blocks)}개)")
        return errors

    start_line, body = mermaid_blocks[0]
    non_empty_body = [ln.strip() for ln in body if ln.strip()]
    if not non_empty_body:
        errors.append(f"L{start_line}: Mermaid 블록 본문이 비어 있음")
        return errors

    header = non_empty_body[0]
    if header not in SUPPORTED_MERMAID_HEADERS:
        errors.append(
            f"L{start_line}: 지원하지 않는 Mermaid 헤더 `{header}` (허용: {', '.join(SUPPORTED_MERMAID_HEADERS)})"
        )

    for offset, raw_ln in enumerate(body, start=1):
        ln_no = start_line + offset
        stripped = raw_ln.strip()
        if not stripped or stripped.startswith("%%"):
            continue
        if HTML_TAG_RE.search(stripped):
            errors.append(f"L{ln_no}: Mermaid 라벨 내 HTML 태그 금지: {stripped}")
        if header.startswith("flowchart"):
            if UNQUOTED_RECT_LABEL_RE.search(stripped):
                errors.append(f"L{ln_no}: 사각 노드 라벨은 큰따옴표(`[\"...\"]`)로 감싸야 함: {stripped}")
            if UNQUOTED_DIAMOND_LABEL_RE.search(stripped):
                errors.append(f"L{ln_no}: 마름모 노드 라벨은 큰따옴표(`{{\"...\"}}`)로 감싸야 함: {stripped}")
            if UNQUOTED_EDGE_LABEL_RE.search(stripped):
                errors.append(f"L{ln_no}: 엣지 라벨은 큰따옴표(`|\"...\"|`)로 감싸야 함: {stripped}")

    return errors


def test_docs_intro_mermaid_diagrams() -> None:
    """모든 docs/*.md 교안 첫 도입부에 유효한 Mermaid 도표가 배치되어 있는지 검증한다."""
    all_errors: list[str] = []
    for doc_path in DOC_FILES:
        rel_path = doc_path.relative_to(ROOT_DIR)
        for err in _validate_intro_mermaid(doc_path):
            all_errors.append(f"{rel_path}:{err}")

    assert not all_errors, "교안 도입부 Mermaid 도표 계약 위반:\n" + "\n".join(all_errors)


def test_markdown_gfm_korean_rendering() -> None:
    """모든 학습자용 마크다운 파일이 GFM/CommonMark 한국어 렌더링 규칙을 준수하는지 검증한다."""
    all_errors: list[str] = []
    for md_path in MARKDOWN_FILES:
        rel_path = md_path.relative_to(ROOT_DIR)
        for err in _scan_markdown_file(md_path):
            all_errors.append(f"{rel_path}:{err}")

    assert not all_errors, "GFM 마크다운 렌더링 결함 발견:\n" + "\n".join(all_errors)
