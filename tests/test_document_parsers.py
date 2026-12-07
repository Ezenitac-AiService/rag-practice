"""Tests for multi-format document parsing helper (rag_helpers/document_parsers.py)."""

from pathlib import Path
import pymupdf
import pytest

from rag_helpers.document_parsers import SUPPORTED_EXTENSIONS, parse_uploaded_bytes

FIXTURES_DIR = Path(__file__).parent / "fixtures"
SAMPLES_DIR = Path(__file__).resolve().parent.parent / "data" / "samples"


def test_supported_extensions_include_six_core_formats():
    """Six core document extensions must be registered as supported."""
    assert SUPPORTED_EXTENSIONS == {".txt", ".md", ".html", ".pdf", ".pptx", ".xlsx"}


@pytest.mark.parametrize(
    ("filename", "expected_format", "expected_keyword"),
    [
        ("sample.txt", "txt", "27_RAG"),
        ("sample.md", "md", "카베르네 소비뇽"),
        ("sample.html", "html", "아메리카노"),
        ("sample.pdf", "pdf", "vector search"),
        ("sample.pptx", "pptx", "Speaker note"),
        ("sample.xlsx", "xlsx", "안심 스테이크"),
    ],
)
def test_parse_six_core_formats_with_real_fixtures(filename, expected_format, expected_keyword):
    """Each supported format parses into non-empty metadata-tagged chunks."""
    raw_bytes = (FIXTURES_DIR / filename).read_bytes()
    result = parse_uploaded_bytes(filename, raw_bytes)

    assert result.error_message is None
    assert result.filename == filename
    assert result.file_format == expected_format
    assert len(result.chunks) >= 1

    joined = "\n".join(doc.page_content for doc in result.chunks)
    assert expected_keyword in joined
    for doc in result.chunks:
        assert doc.metadata["source"] == filename
        assert doc.metadata["file_format"] == expected_format
        assert doc.metadata["location"]


def test_html_parser_strips_script_and_style_tags():
    """HTML parsing must exclude embedded script and style noise."""
    raw_bytes = (FIXTURES_DIR / "sample.html").read_bytes()
    result = parse_uploaded_bytes("sample.html", raw_bytes)

    joined = "\n".join(doc.page_content for doc in result.chunks)
    assert "ignore script" not in joined
    assert "font-family" not in joined


def test_legacy_ppt_returns_clear_korean_guidance():
    """Legacy binary .ppt uploads must return a clear Korean re-save notice."""
    raw_bytes = (FIXTURES_DIR / "legacy_sample.ppt").read_bytes()
    result = parse_uploaded_bytes("legacy_sample.ppt", raw_bytes)

    assert result.chunks == []
    assert result.error_message is not None
    assert ".pptx" in result.error_message


def test_corrupt_or_empty_or_unsupported_files_fail_gracefully():
    """Empty, corrupted, and unsupported files return Korean errors without crashing."""
    empty_res = parse_uploaded_bytes("empty.txt", b"   ")
    assert empty_res.chunks == []
    assert empty_res.error_message is not None

    corrupt_bytes = (FIXTURES_DIR / "corrupt.pdf").read_bytes()
    corrupt_res = parse_uploaded_bytes("corrupt.pdf", corrupt_bytes)
    assert corrupt_res.chunks == []
    assert corrupt_res.error_message is not None

    unsupported_res = parse_uploaded_bytes("archive.zip", b"PK\x03\x04")
    assert unsupported_res.chunks == []
    assert unsupported_res.error_message is not None


def _make_image_only_page(doc: pymupdf.Document, text: str | None) -> None:
    """Append a rasterized image-only PDF page (blank if text is None)."""
    src_doc = pymupdf.open()
    src_page = src_doc.new_page()
    if text:
        src_page.insert_text((72, 100), text, fontsize=20)
    pix = src_page.get_pixmap(dpi=150)
    src_doc.close()

    img_page = doc.new_page(width=pix.width, height=pix.height)
    img_page.insert_image(img_page.rect, pixmap=pix)


def test_parse_scanned_pdf_falls_back_to_ocr():
    """Image-only scanned PDF pages must recover text via local OCR fallback."""
    raw_bytes = (SAMPLES_DIR / "sample_scanned.pdf").read_bytes()
    result = parse_uploaded_bytes("sample_scanned.pdf", raw_bytes)

    assert result.error_message is None
    assert result.file_format == "pdf"
    locations = {doc.metadata["location"] for doc in result.chunks}
    assert locations == {"page 1", "page 2"}

    joined = "\n".join(doc.page_content for doc in result.chunks)
    assert "Cabernet Sauvignon 2026" in joined
    assert "Chardonnay Reserve 2025" in joined


def test_parse_mixed_digital_and_scanned_pdf_runs_ocr_only_on_empty_pages(monkeypatch):
    """Digital pages use direct text extraction; only empty pages trigger OCR."""
    mixed_doc = pymupdf.open()
    digital_page = mixed_doc.new_page()
    digital_page.insert_text((72, 100), "Digital Page One Text", fontsize=18)
    _make_image_only_page(mixed_doc, "Scanned Page Two 2026")
    raw_bytes = mixed_doc.tobytes()
    mixed_doc.close()

    import rag_helpers.document_parsers as dp

    ocr_calls = 0
    real_rapid_ocr = dp.RapidOCR

    class SpyRapidOCR:
        def __init__(self) -> None:
            self._inner = real_rapid_ocr()

        def __call__(self, img_bytes: bytes):
            nonlocal ocr_calls
            ocr_calls += 1
            return self._inner(img_bytes)

    monkeypatch.setattr(dp, "RapidOCR", SpyRapidOCR)

    result = parse_uploaded_bytes("mixed.pdf", raw_bytes)
    assert result.error_message is None
    assert ocr_calls == 1
    joined = "\n".join(doc.page_content for doc in result.chunks)
    assert "Digital Page One Text" in joined
    assert "Scanned Page Two 2026" in joined


def test_parse_blank_image_pdf_returns_korean_empty_guidance():
    """A blank image-only PDF with no OCR text returns Korean empty-document guidance."""
    blank_doc = pymupdf.open()
    _make_image_only_page(blank_doc, None)
    raw_bytes = blank_doc.tobytes()
    blank_doc.close()

    result = parse_uploaded_bytes("blank_scan.pdf", raw_bytes)
    assert result.chunks == []
    assert result.error_message is not None
