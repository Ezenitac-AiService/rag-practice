"""Lesson 44: Standalone HTML Parsing & Tag Stripping Base."""

from pathlib import Path
from bs4 import BeautifulSoup

# ====================================================================
# [44단계] HTML(.html) 웹 문서 파싱 기초 (No Streamlit)
# - BeautifulSoup으로 HTML 문서를 분석하고, 검색에 방해되는
#   <script>(자바스크립트)와 <style>(CSS) 태그를 완전히 제거합니다.
# ====================================================================
print("=" * 60)
print("[이전 단계] 43단계: .txt/.md 순수 텍스트 읽기 기초를 실습했음")
print(
    "[이번 단계] 44단계: BeautifulSoup으로 HTML 본문 텍스트만 깔끔히 "
    "추출"
)
print(
    "[다음 단계] 45단계: PowerPoint(.pptx) 슬라이드·노트 및 .ppt 안내"
)
print("=" * 60)

html_path = Path("data/samples/sample.html")
raw_html = html_path.read_text(encoding="utf-8")

soup = BeautifulSoup(raw_html, "html.parser")
# tag.decompose(): 선택한 태그와 그 안의 코드까지 트리에서 완전히
# 삭제합니다.
for tag in soup(["script", "style"]):
    tag.decompose()

clean_text = soup.get_text(separator=" ", strip=True)
preview = " ".join(clean_text.split())[:140]
print(f"\n[{html_path.name} (.html)] 추출 미리보기:")
print(f"   {preview}...")
