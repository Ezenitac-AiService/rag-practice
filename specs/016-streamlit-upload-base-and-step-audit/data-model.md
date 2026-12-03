# Data Model: Upload Base & Transition Audit

## 1. `SavedUploadMetadata` (`34_streamlit_file_upload_base.py`)

| Field | Type | Rule |
| --- | --- | --- |
| `filename` | `str` | Sanitized basename (`Path(uploaded.name).name`); rejects empty names |
| `size_bytes` | `int` | Non-negative byte length (`len(uploaded.getvalue())`) |
| `mime_type` | `str` | `uploaded.type or "application/octet-stream"` |
| `saved_path` | `Path` | Resolved under `outputs/stage34_uploads/<filename>` |

## 2. `TransitionAuditRecord`

- `previous_step: str`, `next_step: str`, `new_concepts: list[str]`, `severity: str`, `subdivision_action: str`
