"""Lesson 34: Streamlit File Upload Reception & Server-Side Save Base."""

from dataclasses import dataclass
from pathlib import Path
import streamlit as st

# ====================================================================
# [34단계] Streamlit 파일 업로드 수신 및 서버 폴더 저장 기초 (No RAG)
# - 기본 Streamlit 웹 UI·세션 상태는 32_streamlit_chatbot.py 참고.
# - 35단계(문서 업로드 RAG)로 넘어가기 전에, 브라우저에서 올린 파일을
#   서버가 바이트(bytes)로 받아 이름·크기·타입을 확인하고 디스크 폴더에
#   안전하게 저장하는 기초 원리만 집중적으로 익힙니다.
# ====================================================================
UPLOAD_DIR = Path("outputs") / "stage34_uploads"


@dataclass(frozen=True)
class SavedUploadMetadata:
    """Metadata for a sanitized uploaded file saved on the server."""

    filename: str
    size_bytes: int
    mime_type: str
    saved_path: Path


def save_uploaded_file(
    raw_name: str,
    raw_bytes: bytes,
    mime_type: str = "application/octet-stream",
    target_dir: Path = UPLOAD_DIR,
) -> SavedUploadMetadata:
    """Sanitize filename and save uploaded bytes to target_dir."""
    # Path(raw_name).name: '../../../etc/passwd' 같은 위험한 경로 문자를
    # 떼어내고 순수 파일명만 남겨 서버 폴더 바깥으로 새지 않게 막습니다.
    clean_name = Path(raw_name).name.strip()
    if not clean_name:
        raise ValueError("유효한 파일 이름이 비어 있습니다.")

    # parents=True, exist_ok=True: 상위 폴더까지 없으면 한 번에 만들고,
    # 이미 있어도 오류를 내지 않습니다.
    target_dir.mkdir(parents=True, exist_ok=True)
    dest_path = target_dir / clean_name

    # Path.write_bytes(): 서버가 받은 이진(bytes) 데이터를 그대로 파일에
    # 기록해 디스크에 영구 저장합니다.
    dest_path.write_bytes(raw_bytes)
    return SavedUploadMetadata(
        filename=clean_name,
        size_bytes=len(raw_bytes),
        mime_type=mime_type or "application/octet-stream",
        saved_path=dest_path,
    )


def list_saved_files(target_dir: Path = UPLOAD_DIR) -> list[Path]:
    """Return sorted list of files currently saved in target_dir."""
    if not target_dir.exists():
        return []
    return sorted(p for p in target_dir.iterdir() if p.is_file())


def clear_upload_dir(target_dir: Path = UPLOAD_DIR) -> int:
    """Delete all saved files inside target_dir and return count."""
    removed = 0
    for file_path in list_saved_files(target_dir):
        file_path.unlink()
        removed += 1
    return removed


st.set_page_config(
    page_title="34단계: 파일 업로드 저장 기초",
    page_icon="📁",
    layout="centered",
    initial_sidebar_state="collapsed",
)
st.title("📁 34단계: Streamlit 파일 업로드 및 서버 저장 기초")

with st.expander(
    "단계 안내 ([이전 단계] → [이번 단계] → [다음 단계])",
    expanded=False,
):
    st.markdown(
        "- **[이전 단계]** 33단계: 고정된 PDF 벡터 저장소 기반 웹 "
        "RAG 챗봇을 구현했음\n"
        "- **[이번 단계]** 34단계: `st.file_uploader`로 파일을 받아 "
        "메타데이터를 확인하고 서버 폴더(`outputs/stage34_uploads/`)에 "
        "저장\n"
        "- **[다음 단계]** 35단계: 저장/수신한 문서를 청킹·임베딩해 "
        "세션 전용 FAISS RAG에 연결"
    )

# st.file_uploader: 브라우저에서 파일을 선택하면 UploadedFile 객체를
# 돌려주고, 아직 선택하지 않았으면 None을 반환합니다.
uploaded = st.file_uploader(
    "서버로 보낼 파일 선택",
    type=["txt", "md", "pdf"],
    key="stage34_uploader",
)

if uploaded is not None:
    file_bytes = uploaded.getvalue()
    mime = uploaded.type or "application/octet-stream"
    st.info(
        f"수신 확인 — 파일명: `{Path(uploaded.name).name}` | "
        f"크기: {len(file_bytes):,} bytes | 형식: `{mime}`"
    )
    if st.button("서버 폴더에 저장", key="save_upload_btn", width="stretch"):
        saved = save_uploaded_file(uploaded.name, file_bytes, mime)
        st.success(
            f"서버 저장 완료: `{saved.saved_path}` "
            f"({saved.size_bytes:,} bytes)"
        )
else:
    st.caption("먼저 위에서 `.txt`, `.md`, `.pdf` 파일을 선택해 주세요.")

st.divider()
st.subheader("서버 저장 폴더 목록 (`outputs/stage34_uploads/`)")
if st.button("저장 폴더 비우기", key="clear_uploads_btn", width="stretch"):
    deleted = clear_upload_dir()
    st.success(f"저장 폴더에서 {deleted}개 파일을 비웠습니다.")

saved_files = list_saved_files()
if saved_files:
    for item in saved_files:
        st.write(f"- `{item.name}` ({item.stat().st_size:,} bytes)")
else:
    st.caption("현재 저장된 파일이 없습니다.")
