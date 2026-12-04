# Data Model & Triage Matrix: Curriculum Lesson Edit Triage

**Feature**: `018-review-lesson-edits` | **Date**: 2026-12-04

## 1. Workspace File Inventory

| File Path | Role | In Scope? | Status / Disposition Summary |
| --- | --- | --- | --- |
| `35_web_doc_upload_rag.py` | Lesson Script (Stage 35) | Yes | Keep with Correction (1 logical hunk + 1 indentation fix) |
| `41_category_store_base.py` | Lesson Script (Stage 41) | Yes | Mixed: Revert formatting/docstring hunks; Keep with Correction for multi-doc/chunk expansion |
| `docs/41_영구_카테고리_컬렉션_기초.md` | Companion Guide (Stage 41) | Yes (Sync Target) | Update to match kept Stage 41 examples & chunk counts (`FR-007`) |
| `tests/test_lab_outputs.py` | Automated Output Test | Yes (Sync Target) | Update Stage 41 stdout assertions to match kept output (`FR-007`) |
| `.agents/skills/speckit-*/SKILL.md` (9 files) | Tooling / Skills | No (`FR-008`) | Out of scope — leave untouched |
| `.specify/*` (11 files) | Spec Kit Config & Scripts | No (`FR-008`) | Out of scope — leave untouched |

## 2. Change Hunk Triage Table

| Hunk ID | File & Location | Classification | Proposed Disposition | Rationale & Required Action |
| --- | --- | --- | --- | --- |
| `H-35-01` | `35_web_doc_upload_rag.py` (`L77-85, 112-128, 138-164, 201`) | Intentional Improvement | **Keep with Correction** | Replaces stale `*_11` / `messages_stage11` session keys with `*_35` / `messages_stage35`. Fix 4-space continuation indentation on `parsed.chunks,` (`L115`). |
| `H-41-01` | `41_category_store_base.py` (`L1-4, L55-58`) | Mistake / Unintended | **Revert** | Collapsing docstrings to single lines (`80` and `83` chars) violates the 79-char projector limit. Restore wrapped baseline docstrings. |
| `H-41-02` | `41_category_store_base.py` (`L15, L32, L50, L70`) | Unintended / Unsubstantiated | **Revert** | Extra blank lines around top-level statements lack pedagogical rationale (`FR-003`). Restore baseline spacing. |
| `H-41-03` | `41_category_store_base.py` (`L21`, `L71-119, 124-134, 140-151`) | Intentional Improvement | **Keep with Correction** | Multi-file (`3` files, `5` chunks per collection) + `[실습 1]`–`[실습 4]` + `policy` & `menu` side-by-side search clearly proves partial `source` replacement and collection isolation. Wrap `L137` (`98` chars) `<= 79`, fix `print( f"..." )` spacing (`L121-122`), align bullet spacing (`L146, L151`), and update `[이전 단계] 34단계` -> `35단계` (`L21`) to match `H-41-SYNC-DOC`. |
| `H-41-SYNC-DOC` | `docs/41_영구_카테고리_컬렉션_기초.md` | Companion Sync (`FR-007`) | **Update** | Sync tree diagram (`hr_notice.txt`, `expense_guide.txt`, `security_rule.txt`, `cafe_coffee.txt`, `cafe_bakery.txt`, `cafe_event.txt`), chunk count (`1` -> `5`), and stage `34` -> `35` link label. |
| `H-41-SYNC-TEST` | `tests/test_lab_outputs.py` (`L122-123`) | Verification Sync (`FR-007`) | **Update** | Update expected stdout assertions for `41_category_store_base.py` (`총 청크 수:`, `5개 -> 5개`, `'policy' 컬렉션 한정 검색 결과`, `'menu' 컬렉션 한정 검색 결과`). |

## 3. Disposition State Transitions

```text
Unreviewed Hunk
  ├─[Intentional + Standards Met]──────────────────────▶ Keep
  ├─[Intentional + Style/Width/Sync Gap]───────────────▶ Keep with Correction ─▶ Verified
  └─[Mistake / Unintended / Unsubstantiated (FR-003)]──▶ Revert ───────────────▶ Baseline Restored
```

## 4. Approval Gate (`FR-006`)

No file edits or reverts in `35_web_doc_upload_rag.py`, `41_category_store_base.py`, `docs/41_영구_카테고리_컬렉션_기초.md`, or `tests/test_lab_outputs.py` are executed until the maintainer explicitly approves the triage matrix above.
