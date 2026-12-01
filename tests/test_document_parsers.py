"""Tests for multi-format document parsing helper (rag_helpers/document_parsers.py)."""

from pathlib import Path
import pytest

from rag_helpers.document_parsers import SUPPORTED_EXTENSIONS, parse_uploaded_bytes

FIXTURES_DIR = Path(__file__).parent / "fixtures"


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
