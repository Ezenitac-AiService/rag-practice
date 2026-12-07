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
    ("34_streamlit_file_upload_base.py", "34단계"),
    ("35_web_doc_upload_rag.py", "35단계"),
    ("42_category_rag_chatbot.py", "42단계"),
    ("49_multiformat_rag_chatbot.py", "49단계"),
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


def test_step_33_self_evaluation_expander_offline_presets() -> None:
    """33단계 접이식 자가 평가 패널이 오프라인 정상/환각 프리셋을 RAG Triad로 진단한다."""
    at = AppTest.from_file(str(ROOT_DIR / "33_streamlit_rag_chatbot.py"), default_timeout=60).run()
    assert not at.exception

    # 1) 기본 '정상 근거 답변 예시' 평가 실행
    at.button(key="run_self_eval_btn").click().run()
    assert not at.exception
    assert any("통과" in s.value for s in at.success)

    # 2) '환각(숫자 왜곡) 실패 예시' 선택 후 실패 진단 확인
    at.selectbox(key="self_eval_preset").select("환각(숫자 왜곡) 실패 예시").run()
    at.button(key="run_self_eval_btn").click().run()
    assert not at.exception
    assert any("Groundedness" in e.value and "개선 안내" in e.value for e in at.error)

    # 3) '범위 밖 질문 거절 예시' 선택 후 통과 확인
    at.selectbox(key="self_eval_preset").select("범위 밖 질문 거절 예시").run()
    at.button(key="run_self_eval_btn").click().run()
    assert not at.exception
    assert any("통과" in s.value for s in at.success)

    # 4) '최근 채팅 답변 직접 점검' 세션 상태 연동 + 빈 키워드 가드 + 대화 초기화 동기화 확인
    at.session_state["latest_rag_turn"] = {
        "context": "전자정부 웹사이트 UI/UX 가이드라인은 일관된 탐색 구조를 권장합니다.",
        "answer": "가이드라인은 일관된 탐색 구조를 권장합니다.",
    }
    at.run()
    at.selectbox(key="self_eval_preset").select("최근 채팅 답변 직접 점검").run()
    at.text_input(key="self_eval_facts_input").set_value("").run()
    at.button(key="run_self_eval_btn").click().run()
    assert any("1개 이상" in w.value for w in at.warning)

    at.text_input(key="self_eval_facts_input").set_value("일관, 탐색 구조").run()
    at.button(key="run_self_eval_btn").click().run()
    assert any("통과" in s.value for s in at.success)

    at.button(key="clear_chat_history_btn").click().run()
    assert not at.exception
    assert at.session_state["latest_rag_turn"] is None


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


def test_step_41_and_43_to_48_cli_outputs_match_lesson_topics() -> None:
    """41단계와 43~48단계(확장자별·OCR 비-Streamlit CLI 파싱) 실제 출력을 검증한다."""
    p41 = subprocess.run(
        [sys.executable, str(ROOT_DIR / "41_category_store_base.py")],
        cwd=ROOT_DIR,
        text=True,
        capture_output=True,
        timeout=90,
        check=True,
    )
    assert "초기 적재 후 컬렉션별 총 청크 수:" in p41.stdout
    assert "policy=5개, menu=" in p41.stdout
    assert "'hr_notice.txt' 재적재 후 policy 총 청크 수: 5개 -> 5개" in p41.stdout
    assert "'policy' 컬렉션 한정 검색 결과" in p41.stdout
    assert "'menu' 컬렉션 한정 검색 결과" in p41.stdout

    extension_checks = [
        ("43_txt_md_parser_base.py", ["[sample.txt", "[sample.md"]),
        ("44_html_parser_base.py", ["[sample.html"]),
        ("45_pptx_parser_base.py", ["[sample.pptx", ".ppt"]),
        ("46_xlsx_parser_base.py", ["[car_prices.xlsx"]),
        ("47_pdf_parser_base.py", ["전자정부웹사이트UIUX가이드라인.pdf"]),
        (
            "48_ocr_pdf_parser_base.py",
            ["sample_scanned.pdf", "길이: 0자", "Cabernet Sauvignon 2026"],
        ),
    ]
    for script_name, markers in extension_checks:
        proc = subprocess.run(
            [sys.executable, str(ROOT_DIR / script_name)],
            cwd=ROOT_DIR,
            text=True,
            capture_output=True,
            timeout=60,
            check=True,
        )
        for marker in markers:
            assert marker in proc.stdout, f"{script_name} 출력에 {marker}가 누락되었습니다."


def test_step_23_and_24_avoid_ocr_and_deprecated_loader_warnings() -> None:
    """23단계(마크다운 기초)와 24단계(현대적 PDF RAG) 출력 및 경고 방지 옵션을 검증한다."""
    p23 = subprocess.run(
        [sys.executable, str(ROOT_DIR / "23_markdown_pdf_base.py")],
        cwd=ROOT_DIR,
        text=True,
        capture_output=True,
        timeout=60,
        check=True,
    )
    assert "변환된 유효 페이지 수:" in p23.stdout
    assert "생성된 구조 청크 수:" in p23.stdout
    assert "샘플 청크 메타데이터:" in p23.stdout

    src24 = (ROOT_DIR / "24_modern_pdf_rag.py").read_text(encoding="utf-8")
    assert "use_ocr=False" in src24
    assert "langchain_community" not in src24


def test_step_34_file_upload_save_and_clear(tmp_path: Path) -> None:
    """34단계 파일 업로드 기초 앱이 파일명 정제 저장·목록·초기화를 수행하고 AppTest가 동작한다."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "stage34_upload", ROOT_DIR / "34_streamlit_file_upload_base.py"
    )
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    saved = mod.save_uploaded_file(
        "../../evil_path/hello.txt", b"hello upload", "text/plain", target_dir=tmp_path
    )
    assert saved.filename == "hello.txt"
    assert saved.size_bytes == 12
    assert (tmp_path / "hello.txt").read_bytes() == b"hello upload"
    assert [p.name for p in mod.list_saved_files(tmp_path)] == ["hello.txt"]
    assert mod.clear_upload_dir(tmp_path) == 1
    assert mod.list_saved_files(tmp_path) == []

    at = AppTest.from_file(
        str(ROOT_DIR / "34_streamlit_file_upload_base.py"), default_timeout=30
    ).run()
    assert not at.exception
    at.button(key="clear_uploads_btn").click().run()
    assert not at.exception
    assert any("비웠습니다" in s.value for s in at.success)


def test_step_25_ocr_pdf_base_extracts_scanned_text() -> None:
    """25단계 OCR 스크립트가 이미지형 PDF에서 get_text 0자와 RapidOCR 추출 결과를 대조 출력한다."""
    p25 = subprocess.run(
        [sys.executable, str(ROOT_DIR / "25_ocr_pdf_base.py")],
        cwd=ROOT_DIR,
        text=True,
        capture_output=True,
        timeout=60,
        check=True,
    )
    assert "outputs/scanned_sample.pdf" in p25.stdout
    assert "일반 텍스트 추출(get_text) 결과 길이: 0자" in p25.stdout
    assert "RapidOCR 추출 줄 수:" in p25.stdout
    assert "Cabernet Sauvignon" in p25.stdout
    assert "신뢰도(score):" in p25.stdout
    assert "원본 텍스트 완전 일치 여부: True" in p25.stdout
