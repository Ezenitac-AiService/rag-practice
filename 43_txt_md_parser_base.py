"""Lesson 43: Standalone Plain Text (.txt) & Markdown (.md) Parsing Base."""

from pathlib import Path

# ====================================================================
# [43단계] 일반 텍스트(.txt) · 마크다운(.md) 파싱 기초 (No Streamlit)
# - 다중 포맷 웹 RAG(49단계) 전에 각 확장자별 텍스트 추출 원리를
#   하나씩 독립적으로 익힙니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 42단계: 카테고리별로 문서를 영구 관리하는 웹 RAG "
    "챗봇을 완성했음"
)
print(
    "[이번 단계] 43단계: .txt와 .md 파일을 UTF-8 문자열로 읽고 비교"
)
print("[다음 단계] 44단계: HTML 태그(<script>/<style>) 제거 파싱 기초")
print("=" * 60)

samples_dir = Path("data/samples")
for filename in ("sample.txt", "sample.md"):
    path = samples_dir / filename
    # encoding="utf-8": 한글 문서가 깨지지 않도록 UTF-8 인코딩을 명시합니다.
    text = path.read_text(encoding="utf-8")
    preview = " ".join(text.split())[:140]
    print(f"\n[{path.name} ({path.suffix.lower()})] 추출 미리보기:")
    print(f"   {preview}...")
