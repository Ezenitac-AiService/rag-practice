"""GitHub Flavored Markdown (GFM) / CommonMark 한국어 렌더링 회귀 테스트."""

import re
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
MARKDOWN_FILES = [ROOT_DIR / "README.md", *sorted((ROOT_DIR / "docs").glob("*.md"))]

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
    """README.md와 docs/*.md 교안 파일이 모두 존재하는지 확인한다."""
    assert (ROOT_DIR / "README.md").is_file()
    assert len(list((ROOT_DIR / "docs").glob("*.md"))) >= 25


def test_markdown_gfm_korean_rendering() -> None:
    """모든 학습자용 마크다운 파일이 GFM/CommonMark 한국어 렌더링 규칙을 준수하는지 검증한다."""
    all_errors: list[str] = []
    for md_path in MARKDOWN_FILES:
        rel_path = md_path.relative_to(ROOT_DIR)
        for err in _scan_markdown_file(md_path):
            all_errors.append(f"{rel_path}:{err}")

    assert not all_errors, "GFM 마크다운 렌더링 결함 발견:\n" + "\n".join(all_errors)
