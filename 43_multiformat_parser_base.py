"""Lesson 43: Standalone Multi-Format Document Extraction Base."""

from pathlib import Path
from bs4 import BeautifulSoup
import openpyxl
import pymupdf
from pptx import Presentation

# ====================================================================
# [43단계] 다중 문서 포맷(.txt, .md, .html, .pptx, .xlsx, .pdf) 파싱
# 기초 (단일 파일)
# - 공용 헬퍼(document_parsers.py) 없이 각 포맷에서 텍스트가 어떻게
#   추출되는지 직접 확인합니다.
# - HTML은 <script>/<style>을 제거하고, PPTX는 슬라이드 본문과 발표자
#   노트를 함께 읽어야 합니다.
# ====================================================================
print("=" * 60)
print(
    "[이전 단계] 42단계: 카테고리별로 문서를 영구 관리하는 웹 RAG "
    "챗봇을 완성했음"
)
print(
    "[이번 단계] 43단계: 단일 파일로 6가지 문서 포맷 직접 파싱 및 "
    "구형 .ppt 안내 체험"
)
print(
    "[다음 단계] 44단계: 다양한 파일 포맷을 웹에서 바로 업로드하는 "
    "통합 카테고리 RAG"
)
print("=" * 60)

samples_dir = Path("data/samples")
default_files = [
    samples_dir / "sample.txt",
    samples_dir / "sample.md",
    samples_dir / "sample.html",
    samples_dir / "sample.pptx",
    Path("car_prices.xlsx"),
    Path("전자정부웹사이트UIUX가이드라인.pdf"),
    # 구형 .ppt 안내 동작 확인용 예시 경로
    Path("legacy_presentation.ppt"),
]

custom = input(
    "\n1) 특정 파일만 확인하려면 경로를 입력하세요 "
    "(Enter 시 전체 기본 샘플 실행): "
).strip()
targets = [Path(custom)] if custom else default_files

for path in targets:
    # path.suffix.lower(): 파일 확장자(.TXT, .Pdf 등)를 소문자로 통일해
    # 대소문자 구분 없이 포맷을 판별합니다.
    ext = path.suffix.lower()
    if ext == ".ppt":
        # 구형 .ppt(이진 바이너리)는 텍스트 구조가 복잡해 깨질 수 있으므로
        # 오류 대신 .pptx 변환 안내를 출력하고 다음 파일로 건너뜁니다.
        print(
            f"\n[{path.name}] -> 안내: 구형 .ppt(바이너리) 형식은 "
            f"직접 파싱이 불안정하므로 PowerPoint에서 .pptx로 저장 "
            f"후 사용해 주세요."
        )
        continue
    if not path.exists():
        print(f"\n[{path.name}] -> 파일을 찾을 수 없습니다: {path}")
        continue

    if ext in {".txt", ".md"}:
        text = path.read_text(encoding="utf-8")
    elif ext == ".html":
        # [새 개념 1] BeautifulSoup HTML 파싱 & 불필요 태그 제거
        # - 웹페이지의 <script>(자바스크립트)와 <style>(CSS)은 검색에
        #   방해가 되므로 tag.decompose()로 트리에서 완전히 도려냅니다.
        soup = BeautifulSoup(
            path.read_text(encoding="utf-8"),
            "html.parser",
        )
        for tag in soup(["script", "style"]):
            tag.decompose()
        text = soup.get_text(separator=" ", strip=True)
    elif ext == ".pptx":
        # [새 개념 2] python-pptx 슬라이드 본문 + 발표자 노트 결합
        # - enumerate(..., start=1): 슬라이드 번호를 1부터 세기 위해
        #   start=1 옵션을 줍니다.
        prs = Presentation(str(path))
        parts = []
        for idx, slide in enumerate(prs.slides, start=1):
            body = " ".join(
                s.text.strip() for s in slide.shapes
                if s.has_text_frame and s.text.strip()
            )
            # 삼항 연산자(A if 조건 else B): 발표자 노트가 있을 때만
            # 텍스트를 꺼내고, 없으면 빈 문자열("")로 처리합니다.
            notes = (
                slide.notes_slide.notes_text_frame.text.strip()
                if slide.has_notes_slide else ""
            )
            parts.append(f"[슬라이드 {idx}] {body} | 노트: {notes}")
        text = "\n".join(parts)
    elif ext == ".xlsx":
        # [새 개념 3] openpyxl 엑셀 수식 결과값 읽기(data_only=True)
        # - data_only=True를 켜야 '=SUM(...)' 수식 식 자체가 아니라
        #   실제 계산된 숫자 결과를 읽어옵니다.
        wb = openpyxl.load_workbook(path, data_only=True)
        ws = wb.active
        rows = [
            " | ".join(str(c) for c in row if c is not None)
            for row in ws.iter_rows(max_row=3, values_only=True)
        ]
        text = "\n".join(rows)
    elif ext == ".pdf":
        with pymupdf.open(path) as doc:
            text = doc[0].get_text()
    else:
        text = f"지원하지 않는 확장자입니다: {ext}"

    preview = " ".join(text.split())[:140]
    print(f"\n[{path.name} ({ext})] 추출 미리보기:\n   {preview}...")
