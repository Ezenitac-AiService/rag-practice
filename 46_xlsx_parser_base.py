"""Lesson 46: Standalone Excel (.xlsx) Table Parsing Base."""

from pathlib import Path
import openpyxl

# ====================================================================
# [46단계] 엑셀(.xlsx) 표 데이터 파싱 기초 (No Streamlit)
# - openpyxl의 data_only=True 옵션을 켜야 '=SUM(...)' 수식 문자열이
#   아니라 계산이 끝난 실제 값(숫자/문자)을 읽어옵니다.
# ====================================================================
print("=" * 60)
print("[이전 단계] 45단계: .pptx 슬라이드·노트 추출과 .ppt 안내 실습")
print("[이번 단계] 46단계: openpyxl로 .xlsx 시트의 행/열 데이터 추출")
print("[다음 단계] 47단계: PDF(.pdf) 페이지 단위 텍스트 추출 기초")
print("=" * 60)

xlsx_path = Path("car_prices.xlsx")
wb = openpyxl.load_workbook(xlsx_path, data_only=True)
ws = wb.active

# values_only=True: 셀 스타일 객체 대신 셀 안의 실제 값만 튜플로 받습니다.
rows = [
    " | ".join(str(cell) for cell in row if cell is not None)
    for row in ws.iter_rows(max_row=4, values_only=True)
]
preview = " ".join("\n".join(rows).split())[:140]
print(f"\n[{xlsx_path.name} (.xlsx)] 추출 미리보기:")
print(f"   {preview}...")
