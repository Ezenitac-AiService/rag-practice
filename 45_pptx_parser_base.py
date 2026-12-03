"""Lesson 45: Standalone PowerPoint (.pptx / .ppt) Parsing Base."""

from pathlib import Path
from pptx import Presentation

# ====================================================================
# [45단계] 발표자료(.pptx / .ppt) 파싱 기초 (No Streamlit)
# - .pptx는 슬라이드 본문 도형(shapes)뿐 아니라 발표자 노트까지 함께
#   읽어야 핵심 설명이 빠지지 않습니다.
# - 구형 .ppt(이진 바이너리)는 .pptx로 변환하도록 안전 안내합니다.
# ====================================================================
print("=" * 60)
print("[이전 단계] 44단계: HTML 본문 추출 및 태그 제거를 실습했음")
print(
    "[이번 단계] 45단계: .pptx 슬라이드·발표자 노트 추출 및 .ppt 안내"
)
print("[다음 단계] 46단계: 엑셀(.xlsx) 수식 결과값 표 파싱 기초")
print("=" * 60)

targets = [
    Path("data/samples/sample.pptx"),
    Path("legacy_presentation.ppt"),
]

for path in targets:
    ext = path.suffix.lower()
    if ext == ".ppt":
        print(
            f"\n[{path.name}] -> 안내: 구형 .ppt(바이너리) 형식은 "
            f"직접 파싱이 불안정하므로 PowerPoint에서 .pptx로 저장 "
            f"후 사용해 주세요."
        )
        continue

    prs = Presentation(str(path))
    parts = []
    # enumerate(..., start=1): 슬라이드 번호를 1부터 세어 출력합니다.
    for idx, slide in enumerate(prs.slides, start=1):
        body = " ".join(
            s.text.strip()
            for s in slide.shapes
            if s.has_text_frame and s.text.strip()
        )
        notes = (
            slide.notes_slide.notes_text_frame.text.strip()
            if slide.has_notes_slide
            else ""
        )
        parts.append(f"[슬라이드 {idx}] {body} | 노트: {notes}")

    preview = " ".join("\n".join(parts).split())[:140]
    print(f"\n[{path.name} ({ext})] 추출 미리보기:")
    print(f"   {preview}...")
