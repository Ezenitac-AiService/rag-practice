---

description: "Task list for minimalist Streamlit layout and typography for 24-inch 1920x1200 monitors"
---

# Tasks: Minimalist Streamlit Layout & Typography (`1920x1200`)

**Input**: Design documents from `/specs/006-streamlit-4x3-layout/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`

**Organization**: Tasks are grouped by user story (`US1`–`US3`) for clean parallel execution, keeping every edited `.py` file within 70 display columns.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: User story label (`US1`, `US2`, `US3`)

---

## Phase 1: User Story 1 - Global Theme Typography & Pure Chat Apps (Priority: P1) 🎯 MVP

**Goal**: Configure `.streamlit/config.toml` (`baseFontSize = 16`, compact `headingFontSizes`, compact `paddingTop`/`paddingBottom`) and optimize `31`, `32`, `33` (`layout="centered"`, `initial_sidebar_state="collapsed"`, collapsed step-guide disclosure).

**Independent Test**: `uv run streamlit config show` loads `.streamlit/config.toml` without warnings, and `31`–`33` pass layout/70-col checks.

- [x] T001 [P] [US1] Create `.streamlit/config.toml` with `[theme]` `baseFontSize = 16`, `headingFontSizes = ["1.5rem", "1.25rem", "1.1rem"]`, `paddingTop = "1.5rem"`, and `paddingBottom = "1.5rem"` per `data-model.md`
- [x] T002 [P] [US1] Update `31_streamlit_ui_base.py` to set `layout="centered"`, `initial_sidebar_state="collapsed"`, and convert the permanently expanded `st.info` step guide into a collapsed `st.expander(..., expanded=False)` (<= 70 cols)
- [x] T003 [P] [US1] Update `32_streamlit_chatbot.py` and `33_streamlit_rag_chatbot.py` to set `layout="centered"` and `initial_sidebar_state="collapsed"` in `st.set_page_config` (<= 70 cols)

**Checkpoint**: Global typography and pure chat apps (`31`–`33`) are ready.

---

## Phase 2: User Story 2 - Workflow-Heavy Apps Centered & Auto Sidebar (Priority: P2)

**Goal**: Configure `layout="centered"` and `initial_sidebar_state="auto"` on `34`, `42`, `44`, `52`, `63` so full-screen (`1920x1200`) shows controls while split-screen (`~960x1200`) auto-collapses the sidebar.

**Independent Test**: All five apps pass `quickstart.md` layout/sidebar assertion and 70-col check.

- [x] T004 [P] [US2] Update `34_web_doc_upload_rag.py`, `42_category_rag_chatbot.py`, and `44_multiformat_rag_chatbot.py` to set `layout="centered"` and `initial_sidebar_state="auto"` in `st.set_page_config` (<= 70 cols)
- [x] T005 [P] [US2] Update `52_wine_wiki_rag.py` and `63_voice_chatbot.py` to set `layout="centered"` and `initial_sidebar_state="auto"` in `st.set_page_config` (<= 70 cols)

**Checkpoint**: Workflow apps (`34`–`52`, `63`) are responsive on both full and split 24-inch screens.

---

## Phase 3: User Story 3 - Multimodal Vision Apps & Deprecation Cleanup (Priority: P3)

**Goal**: Configure `54` and `64` (`layout="centered"`, `initial_sidebar_state="auto"`) and replace deprecated `use_container_width=True` on sidebar `st.image` with `width="stretch"`.

**Independent Test**: `54` and `64` have zero `use_container_width` references, pass `quickstart.md` checks, and fit <= 70 display columns.

- [x] T006 [P] [US3] Update `54_wine_sommelier_vision_rag.py` to set `layout="centered"`, `initial_sidebar_state="auto"`, and replace `use_container_width=True` on `st.image` with `width="stretch"` (<= 70 cols)
- [x] T007 [P] [US3] Update `64_voice_rag_chatbot.py` to set `layout="centered"`, `initial_sidebar_state="auto"`, and replace `use_container_width=True` on `st.image` with `width="stretch"` (<= 70 cols)

**Checkpoint**: All 10 Streamlit apps and `.streamlit/config.toml` are updated.

---

## Phase 4: Polish & Verification

**Purpose**: Verify zero config warnings, zero deprecated parameters, 70-column compliance, and zero test regressions.

- [x] T008 Run `quickstart.md` verification (`uv run streamlit config show`, 10-app `layout`/`sidebar`/`use_container_width` check, 70-column check across all 50 files, `AppTest` smoke check on `31_streamlit_ui_base.py`, `uv run python -W error -m py_compile [1-6][0-9]_*.py`, and `uv run pytest -v`)

---

## Dependencies & Execution Order

- **T001–T007** touch disjoint files and can all run in parallel, followed by **T008** full verification.
