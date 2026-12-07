"""Multi-format document parsing helpers for Stages 11-18."""

from dataclasses import dataclass
import io
from pathlib import Path
from bs4 import BeautifulSoup
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
import openpyxl
from pptx import Presentation
import pymupdf
from rapidocr_onnxruntime import RapidOCR

from rag_helpers.rag_utils import filter_non_empty_chunks, split_markdown_with_headers

SUPPORTED_EXTENSIONS = {".txt", ".md", ".html", ".pdf", ".pptx", ".xlsx"}


@dataclass(frozen=True)
class ParseResult:
    """Structured result returned by parse_uploaded_bytes."""

    filename: str
    file_format: str
    chunks: list[Document]
    error_message: str | None = None


def _decode_text_bytes(raw_bytes: bytes) -> str:
    """Decode text bytes using UTF-8 with CP949/UTF-8-sig fallbacks for Korean files."""
    # 한국어 윈도우 환경에서 저장된 텍스트 파일은 UTF-8 또는 CP949(EUC-KR 확장) 인코딩을 자주 사용합니다.
    for encoding in ("utf-8-sig", "utf-8", "cp949"):
        try:
            return raw_bytes.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw_bytes.decode("utf-8", errors="replace")


def _split_plain_text(
    text: str,
    *,
    filename: str,
    file_format: str,
    location: str,
    chunk_size: int,
    chunk_overlap: int,
) -> list[Document]:
    """Split plain text into metadata-tagged Document chunks."""
    if not text or not text.strip():
        return []
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    docs = splitter.create_documents(
        [text],
        metadatas=[{"source": filename, "file_format": file_format, "location": location}],
    )
    return filter_non_empty_chunks(docs)


def _parse_html(raw_bytes: bytes, filename: str, chunk_size: int, chunk_overlap: int) -> list[Document]:
    """Extract clean visible text from HTML while removing script/style/nav noise."""
    html_text = _decode_text_bytes(raw_bytes)
    soup = BeautifulSoup(html_text, "html.parser")
    # 화면에 보이지 않는 스크립트(<script>)나 스타일(<style>) 태그는 검색에 방해되므로 제거합니다.
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    lines = [line.strip() for line in soup.get_text(separator="\n").splitlines() if line.strip()]
    cleaned = "\n".join(lines)
    return _split_plain_text(
        cleaned,
        filename=filename,
        file_format="html",
        location="html_body",
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )


def _parse_pdf(raw_bytes: bytes, filename: str, chunk_size: int, chunk_overlap: int) -> list[Document]:
    """Parse PDF bytes into markdown-structured chunks preserving page/header metadata."""
    pdf_doc = pymupdf.open(stream=raw_bytes, filetype="pdf")
    ocr_engine: RapidOCR | None = None
    try:
        all_chunks: list[Document] = []
        for page_idx, page in enumerate(pdf_doc, start=1):
            page_text = page.get_text("text")
            if not page_text.strip():
                # 일반 텍스트가 비어 있는 페이지는 이미지 기반 스캔 페이지로 간주해
                # 48단계에서 익힌 로컬 RapidOCR로 글자를 추출하는 폴백을 수행합니다.
                # (참고: 아직 53단계 Vision LLM 실습 전이므로 Vision LLM 코드는 넣지 않고,
                #  한국어 스캔 문서나 이미지형 표·도표는 53단계 Vision LLM으로 확장함을 안내합니다.)
                if ocr_engine is None:
                    ocr_engine = RapidOCR()
                png_bytes = page.get_pixmap(dpi=150).tobytes("png")
                ocr_result, _ = ocr_engine(png_bytes)
                page_text = "\n".join(item[1] for item in (ocr_result or []))
            if not page_text.strip():
                continue
            page_chunks = _split_plain_text(
                page_text,
                filename=filename,
                file_format="pdf",
                location=f"page {page_idx}",
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
            )
            all_chunks.extend(page_chunks)
        return filter_non_empty_chunks(all_chunks)
    finally:
        pdf_doc.close()


def _parse_pptx(raw_bytes: bytes, filename: str, chunk_size: int, chunk_overlap: int) -> list[Document]:
    """Extract slide text and speaker notes from PowerPoint .pptx bytes."""
    prs = Presentation(io.BytesIO(raw_bytes))
    all_chunks: list[Document] = []
    for slide_idx, slide in enumerate(prs.slides, start=1):
        parts: list[str] = []
        for shape in slide.shapes:
            if getattr(shape, "has_text_frame", False) and shape.text_frame.text.strip():
                parts.append(shape.text_frame.text.strip())
            if getattr(shape, "has_table", False):
                for row in shape.table.rows:
                    row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
                    if row_text:
                        parts.append(row_text)
        # 발표자 노트(Speaker notes)도 강의/발표 핵심 설명이 담기므로 함께 추출합니다.
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            note_text = slide.notes_slide.notes_text_frame.text.strip()
            if note_text:
                parts.append(f"[발표자 노트] {note_text}")

        slide_text = "\n".join(parts)
        if slide_text.strip():
            all_chunks.extend(
                _split_plain_text(
                    slide_text,
                    filename=filename,
                    file_format="pptx",
                    location=f"slide {slide_idx}",
                    chunk_size=chunk_size,
                    chunk_overlap=chunk_overlap,
                )
            )
    return filter_non_empty_chunks(all_chunks)


def _parse_xlsx(raw_bytes: bytes, filename: str, chunk_size: int, chunk_overlap: int) -> list[Document]:
    """Extract worksheet rows from Excel .xlsx bytes with sheet metadata."""
    wb = openpyxl.load_workbook(io.BytesIO(raw_bytes), data_only=True, read_only=True)
    try:
        all_chunks: list[Document] = []
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            rows_iter = ws.iter_rows(values_only=True)
            headers: list[str] | None = None
            lines: list[str] = []
            for row in rows_iter:
                values = [str(cell).strip() if cell is not None else "" for cell in row]
                if not any(values):
                    continue
                if headers is None:
                    headers = values
                    lines.append(" | ".join(h for h in headers if h))
                else:
                    pairs = [
                        f"{headers[i]}: {val}" if i < len(headers) and headers[i] else val
                        for i, val in enumerate(values)
                        if val
                    ]
                    if pairs:
                        lines.append(", ".join(pairs))

            sheet_text = "\n".join(lines)
            if sheet_text.strip():
                all_chunks.extend(
                    _split_plain_text(
                        sheet_text,
                        filename=filename,
                        file_format="xlsx",
                        location=f"sheet: {sheet_name}",
                        chunk_size=chunk_size,
                        chunk_overlap=chunk_overlap,
                    )
                )
        return filter_non_empty_chunks(all_chunks)
    finally:
        wb.close()


def parse_uploaded_bytes(
    filename: str,
    raw_bytes: bytes,
    *,
    chunk_size: int = 700,
    chunk_overlap: int = 50,
) -> ParseResult:
    """Parse raw uploaded bytes into metadata-tagged Document chunks or a Korean error_message."""
    clean_name = Path(filename).name.strip() or "uploaded_file"
    ext = Path(clean_name).suffix.lower()
    file_format = ext.lstrip(".") or "unknown"

    if ext == ".ppt":
        return ParseResult(
            filename=clean_name,
            file_format="ppt",
            chunks=[],
            error_message=(
                "레거시 .ppt 형식은 직접 지원되지 않습니다. "
                "PowerPoint에서 .pptx로 다시 저장한 뒤 업로드해 주세요."
            ),
        )

    if ext not in SUPPORTED_EXTENSIONS:
        supported_str = ", ".join(sorted(SUPPORTED_EXTENSIONS))
        return ParseResult(
            filename=clean_name,
            file_format=file_format,
            chunks=[],
            error_message=f"지원하지 않는 파일 형식입니다({ext or '확장자 없음'}). 지원 형식: {supported_str}",
        )

    if not raw_bytes or not raw_bytes.strip():
        return ParseResult(
            filename=clean_name,
            file_format=file_format,
            chunks=[],
            error_message=f"'{clean_name}' 파일 내용이 비어 있습니다.",
        )

    try:
        if ext == ".txt":
            chunks = _split_plain_text(
                _decode_text_bytes(raw_bytes),
                filename=clean_name,
                file_format="txt",
                location="full",
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
            )
        elif ext == ".md":
            md_text = _decode_text_bytes(raw_bytes)
            chunks = split_markdown_with_headers(
                md_text,
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
            )
            for chunk in chunks:
                heading_path = " > ".join(
                    str(chunk.metadata[k]) for k in ("h1", "h2", "h3") if k in chunk.metadata
                )
                chunk.metadata["source"] = clean_name
                chunk.metadata["file_format"] = "md"
                chunk.metadata["location"] = heading_path or "full"
        elif ext == ".html":
            chunks = _parse_html(raw_bytes, clean_name, chunk_size, chunk_overlap)
        elif ext == ".pdf":
            chunks = _parse_pdf(raw_bytes, clean_name, chunk_size, chunk_overlap)
        elif ext == ".pptx":
            chunks = _parse_pptx(raw_bytes, clean_name, chunk_size, chunk_overlap)
        else:  # .xlsx
            chunks = _parse_xlsx(raw_bytes, clean_name, chunk_size, chunk_overlap)
    except Exception as exc:
        return ParseResult(
            filename=clean_name,
            file_format=file_format,
            chunks=[],
            error_message=f"'{clean_name}' 파일을 읽는 중 오류가 발생했습니다(손상되었거나 올바르지 않은 형식): {exc}",
        )

    if not chunks:
        return ParseResult(
            filename=clean_name,
            file_format=file_format,
            chunks=[],
            error_message=f"'{clean_name}' 파일에서 추출할 수 있는 텍스트가 없습니다.",
        )

    return ParseResult(
        filename=clean_name,
        file_format=file_format,
        chunks=chunks,
        error_message=None,
    )
