"""실습 단계별 실제 출력이 학습 주제를 드러내는지 검증하는 오프라인 출력 계약 테스트."""

from pathlib import Path
import subprocess
import sys

import pytest
from streamlit.testing.v1 import AppTest

ROOT_DIR = Path(__file__).resolve().parent.parent

STREAMLIT_LABS = [
    ("31_streamlit_ui_base.py", "31단계"),
    ("32_streamlit_chatbot.py", "32단계"),
    ("33_streamlit_rag_chatbot.py", "33단계"),
    ("34_web_doc_upload_rag.py", "34단계"),
    ("42_category_rag_chatbot.py", "42단계"),
    ("44_multiformat_rag_chatbot.py", "44단계"),
    ("52_wine_wiki_rag.py", "52단계"),
    ("54_wine_sommelier_vision_rag.py", "54단계"),
    ("63_voice_chatbot.py", "63단계"),
    ("64_voice_rag_chatbot.py", "64단계"),
]


@pytest.mark.parametrize("script_name,stage_marker", STREAMLIT_LABS)
def test_streamlit_labs_render_cleanly_and_show_stage_topic(
    script_name: str,
    stage_marker: str,
) -> None:
    """모든 Streamlit 웹 실습(31~64)이 예외 없이 기동되고 단계 안내를 출력하는지 검증한다."""
    script_path = ROOT_DIR / script_name
    at = AppTest.from_file(str(script_path), default_timeout=60).run()

    assert not at.exception, f"{script_name} 렌더링 중 예외 발생: {at.exception}"
    rendered_text = "\n".join(
        [*(m.value for m in at.markdown), *(c.value for c in at.caption)]
    )
    assert stage_marker in rendered_text, (
        f"{script_name} 화면 출력에 '{stage_marker}' 단계 안내가 없습니다."
    )


def test_step_31_echo_ui_interaction() -> None:
    """31단계 웹 UI 기초 앱이 사용자 입력을 세션 상태에 저장하고 에코 응답을 출력한다."""
    at = AppTest.from_file(str(ROOT_DIR / "31_streamlit_ui_base.py"), default_timeout=30).run()
    at.chat_input[0].set_value("출력 검증 테스트").run()

    assert not at.exception
    replies = [m.value for cm in at.chat_message for m in cm.markdown]
    assert any("에코 응답 #1" in r and "출력 검증 테스트" in r for r in replies)


def test_step_12_chunking_cli_shows_pages_chunks_and_overlap() -> None:
    """12단계 CLI 출력이 PDF 페이지 수, 청크 수, 동일 페이지 겹침(Overlap)을 실제로 보여준다."""
    proc = subprocess.run(
        [sys.executable, str(ROOT_DIR / "12_chunking.py")],
        cwd=ROOT_DIR,
        text=True,
        capture_output=True,
        timeout=60,
        check=True,
    )
    assert "불러온 총 페이지 수:" in proc.stdout
    assert "유효한 최종 청크 수:" in proc.stdout
    assert "실제 겹침(Overlap) 구간 확인" in proc.stdout


def test_step_41_and_43_cli_outputs_match_lesson_topics() -> None:
    """41단계(컬렉션 분리/중복 교체)와 43단계(6종 파서/.ppt 안내) 실제 출력을 검증한다."""
    p41 = subprocess.run(
        [sys.executable, str(ROOT_DIR / "41_category_store_base.py")],
        cwd=ROOT_DIR,
        text=True,
        capture_output=True,
        timeout=90,
        check=True,
    )
    assert "컬렉션별 저장 청크 수:" in p41.stdout
    assert "'policy' 컬렉션 한정 검색 결과" in p41.stdout

    p43 = subprocess.run(
        [sys.executable, str(ROOT_DIR / "43_multiformat_parser_base.py")],
        cwd=ROOT_DIR,
        input="\n",
        text=True,
        capture_output=True,
        timeout=60,
        check=True,
    )
    for marker in ("[sample.txt", "[sample.md", "[sample.html", "[sample.pptx", "[car_prices.xlsx", ".ppt"):
        assert marker in p43.stdout, f"43단계 출력에 {marker}가 누락되었습니다."


def test_step_23_avoids_ocr_and_deprecated_loader_warnings() -> None:
    """23단계 스크립트가 use_ocr=False를 사용하고 langchain_community 경고를 유발하지 않음을 확인한다."""
    src = (ROOT_DIR / "23_modern_pdf_rag.py").read_text(encoding="utf-8")
    assert "use_ocr=False" in src
    assert "langchain_community" not in src
