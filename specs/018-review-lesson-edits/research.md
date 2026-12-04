# Research: Curriculum Lesson Edit Triage and Disposition

**Feature**: `018-review-lesson-edits` | **Date**: 2026-12-04

## 1. Workspace Inventory & Scope Partitioning

- **Decision**: Partition the 22 uncommitted files reported by `git status` into **2 in-scope lesson files** (`35_web_doc_upload_rag.py`, `41_category_store_base.py`) and **20 out-of-scope tooling/workflow files** (`.agents/skills/speckit-*`, `.specify/*` updated to Spec Kit `1.4.7`).
- **Rationale**: Per `FR-008` and the Session `2026-12-04` clarification, tooling and Spec Kit infrastructure modifications MUST remain untouched and isolated so lesson triage never reverts or conflates workflow upgrades.
- **Alternatives considered**: Bundling `.agents/skills/` and `.specify/` into the lesson triage commit (rejected: mixes tooling upgrades with instructional changes) or reverting them (rejected: unintended loss of installed Spec Kit updates).

## 2. File-by-File Hunk Analysis

### 2.1 `35_web_doc_upload_rag.py`

- **Observed diff**:
  - Lines `77-85`, `112-128`, `138-164`, `201`: Renamed `st.session_state` keys and the explanatory comment from `*_11` / `messages_stage11` to `*_35` / `messages_stage35` (`session_vectorstore_35`, `session_files_35`, `messages_stage35`).
  - Line `115` (adjacent context inside the `FAISS.from_documents(` call): `parsed.chunks,` has 20-space indentation while `embeddings,` on line `116` has 24-space indentation (pre-existing minor alignment issue in the edited block).
  - Projector line-width check: `0` lines over `79` characters (`OVER_79: 0`).
- **Decision**: **Keep with Correction** — retain the `*_35` / `messages_stage35` stage-number alignment (Intentional Improvement fixing leftover stage `11` identifiers after curriculum renumbering) and fix the 4-space continuation indentation on `parsed.chunks,` (line `115`) for clean projector readability.
- **Rationale**: After feature `016` moved the session upload RAG lab to stage `35`, leftover `_11` keys could confuse learners inspecting `st.session_state` on the projector. Fixing `parsed.chunks,` indentation removes a visual distraction inside the same hunk.
- **Alternatives considered**: Reverting to `*_11` (rejected: preserves misleading stage numbers) or keeping without fixing line `115` (rejected: trivial indentation cleanup improves readability).

### 2.2 `41_category_store_base.py`

- **Observed diff** (grouped into 5 logical hunks):
  1. **Hunk A — Docstring flattening** (Lines `1-4`, `55-58`): Collapsed 3-line module docstring (`80` chars) and 4-line `upsert_by_source` docstring (`83` chars) onto single lines, introducing 2 projector line-width violations (`> 79` chars).
     - **Decision**: **Revert** (Unintended formatter/editor collapse / Mistake). Restoring the original wrapped docstrings immediately eliminates both violations.
  2. **Hunk B — Extra blank lines around banner/definitions** (Lines `15`, `32`, `50`, `70`): Added blank lines around the top banner, `DEMO_DB_DIR`, and `upsert_by_source`.
     - **Decision**: **Revert** (Unsubstantiated style drift, per `FR-003` default-to-revert rule; note PEP 8 uses 2 blank lines before top-level `def`, or keep original `9249b25` spacing where clean).
  3. **Hunk C — Multi-document & multi-chunk classroom expansion** (Lines `71-119`, `124-134`, `140-151`): Expanded `policy` from 1 file/1 chunk (`hr_notice.txt`) to 3 files/5 chunks (`hr_notice.txt`, `expense_guide.txt`, `security_rule.txt`), expanded `menu` from 1 file/1 chunk (`cafe_menu.txt`) to 3 files/5 chunks (`cafe_coffee.txt`, `cafe_bakery.txt`, `cafe_event.txt`), added `[실습 1]`–`[실습 4]` step comments, updated `hr_notice.txt` re-ingestion to 2 chunks showing partial replacement (`5 -> 5` without overwriting `expense_guide.txt` or `security_rule.txt`), and added side-by-side `menu_hits` isolation comparison alongside `policy_hits`.
     - **Decision**: **Keep with Correction** (Intentional Pedagogical Improvement).
     - **Corrections required**:
       - Wrap line `137` (`98` chars: `f"2) 'hr_notice.txt' 재적재 후 ..."`) to `<= 79` characters.
       - Fix `print( f"\n1) 초기 적재 후 컬렉션별 총 청크 수: " )` and `print( f"  policy={policy_count}개, menu={menu_count}개" )` (lines `121-122`): remove spaces inside parentheses `print(f"...")` and trailing whitespace.
       - Standardize bullet indentation in `[실습 4]` (`"   - [...]"` vs `" - [...]"`) and verify `<= 79` chars across all added comments and strings.
       - Update the pre-existing `[이전 단계] 34단계` banner string on line `21` if needed? Wait: check `docs/41_영구_카테고리_컬렉션_기초.md` line `17` (`[34. 세션 문서 업로드 RAG][r1]`) which also still says `34` while linking to `35_세션_문서업로드_RAG.md`! Synchronizing `34` -> `35` in `docs/41_영구_카테고리_컬렉션_기초.md` (and `41_category_store_base.py` if approved) prevents stage-number confusion.
  4. **Hunk D — Line `137` (`98` chars) and lines `121-122` (`print( f"..." )` spacing)** (embedded inside Hunk C):
     - **Decision**: **Correct** in place as part of Hunk C (`Keep with Correction`), per `FR-005`.

## 3. Companion Documentation & Test Synchronization (`FR-007`)

- **`docs/35_세션_문서업로드_RAG.md`**: Already aligned with `35_web_doc_upload_rag.py` (`st.session_state` concept, `34` -> `35` -> `41` flow). No `*_11` identifier appears in the doc.
- **`docs/41_영구_카테고리_컬렉션_기초.md`**: Currently reflects the pre-edit 1-file/1-chunk example:
  - Line `17`: `[34. 세션 문서 업로드 RAG][r1]` (links to `35_세션_문서업로드_RAG.md`; label should be `35.`).
  - Lines `36-39`: ASCII tree lists only `hr_notice.txt` and `cafe_menu.txt`.
  - Lines `52-53`, `66-67`: State that `policy` chunk count stays `1` (`1` -> `5` after keeping Hunk C).
  - **Decision**: Update `docs/41_영구_카테고리_컬렉션_기초.md` to reflect the 3-file/5-chunk `policy` and `menu` structure, partial `hr_notice.txt` replacement (`5` chunks), and side-by-side isolation check, while passing `tests/test_markdown_gfm.py`.
- **`tests/test_lab_outputs.py`**:
  - Line `122`: `assert "컬렉션별 저장 청크 수:" in p41.stdout` fails against the updated output `"1) 초기 적재 후 컬렉션별 총 청크 수:"` and does not assert `menu` isolation output or `2) 'hr_notice.txt' 재적재 후` idempotency (`5개 -> 5개`).
  - **Decision**: Update `test_step_41_and_43_to_47_cli_outputs_match_lesson_topics` in `tests/test_lab_outputs.py` to assert the kept `41_category_store_base.py` output markers (`총 청크 수:`, `5개 -> 5개`, `'policy' 컬렉션 한정 검색 결과`, `'menu' 컬렉션 한정 검색 결과`).
