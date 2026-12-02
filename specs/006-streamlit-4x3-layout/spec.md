# Feature Specification: Minimalist Streamlit Layout & Typography for 24-Inch (1920x1200) Displays

**Feature Branch**: `006-streamlit-4x3-layout`  
**Created**: 2026-12-02  
**Status**: Clarified  
**Input**: User description: "Research modern web UI/UX trends and adjust the structural layout, sizing, typography, and widget placement of the 10 Streamlit chatbot lessons (31–64) for trainees coding and running browsers on 24-inch 1920x1200 monitors while following 1600x1200 projector materials."

## Clarifications

### Session 2026-12-02

- Q: What display environment do trainees actually use when running the Streamlit browser? → A: Instructors project code/docs on a `1600x1200` (4:3) projector, while trainees write code and open the Streamlit browser on `24-inch 1920x1200` (16:10) monitors (full-screen `1920x1200` or split-screen `~960x1200`).
- Q: How should page width and font/heading sizing be configured across the 10 Streamlit apps? → A: Unify all 10 apps (`31`–`64`) to centered ergonomic reading width and configure native theme typography/spacing in `.streamlit/config.toml` (readable body font size, compact headings, reduced top/bottom padding, zero custom CSS).
- Q: What initial sidebar state should be used across the 10 Streamlit apps? → A: Pure chat apps (`31`, `32`, `33`) start with the sidebar collapsed, while workflow-heavy apps (`34`, `42`, `44`, `52`, `54`, `63`, `64`) use responsive auto-collapse (expanded on full-screen `1920px`, automatically collapsed on split-screen `~960px`).
- Q: What base and heading font sizes should `.streamlit/config.toml` use for 24-inch `1920x1200` readability? → A: Keep `baseFontSize = 16` for crisp 24-inch body legibility while reducing oversized default headings (`3rem`/48px) via `headingFontSizes = ["1.5rem", "1.25rem", "1.1rem"]`.

## Research & Expert UI/UX Basis

Based on modern AI chatbot UI/UX patterns (ChatGPT, Claude, Gemini) and Streamlit layout/theming guidelines:

1. **Ergonomic Reading Width Across Full & Split 24-Inch (`1920x1200`) Viewports**:
   - Constraining chat threads to centered reading width (~730px) works cleanly in both full-screen (`1920x1200`) and side-by-side split-screen (`~960x1200` IDE + browser), preventing wide-screen line stretching and split-screen cramping.
2. **24-Inch Typography & Minimal Above-the-Fold Chrome**:
   - On a 24-inch `1920x1200` monitor (~94 PPI), keeping `baseFontSize = 16` preserves crisp body readability, while shrinking Streamlit's oversized default `h1` (`3rem` = 48px) down to `1.5rem` (24px) via `headingFontSizes` and tightening `paddingTop`/`paddingBottom` keeps headers unobtrusive above the fold.
   - Converting permanently expanded top instruction alerts (`31`) into collapsed on-demand disclosures prevents non-conversational chrome from pushing chat content down while keeping `31` minimal for beginners.
3. **Responsive Sidebar & Clean Media Sizing**:
   - Responsive auto-collapsing sidebars (`34`–`64`) stay accessible on full-screen without squeezing split-screen `960px` windows.
   - In `54` and `64`, uploaded food-photo previews live inside `st.sidebar` and currently use deprecated `use_container_width=True`; replacing this with `width="stretch"` (or `width=220`) keeps sidebar previews clean and compliant with modern Streamlit.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Minimal Above-the-Fold Chat Viewport & Readable 24-Inch Typography (Priority: P1)

As a trainee running any of the 10 Streamlit chatbots (`31`–`64`) on a 24-inch `1920x1200` monitor (full or split screen), I want compact top headers, collapsed step-guide disclosures, and clean native typography so the conversation area and bottom chat input appear immediately without scrolling.

**Why this priority**: Reducing header chrome and tuning native base/heading typography improves every single web lesson immediately without changing curriculum logic.

**Independent Test**: Launching any of the 10 Streamlit apps at `1920x1200` or `960x1200` displays the compact header, initial greeting, and bottom chat input above the fold with crisp readable text and no horizontal overflow.

**Acceptance Scenarios**:

1. **Given** any Streamlit lesson (`31`–`64`) loaded on a `1920x1200` monitor, **When** the initial page renders, **Then** the top header and collapsed step-guide trigger occupy minimal vertical space and the chat input is immediately visible at the bottom.
2. **Given** a trainee wanting to review `[이전 단계]` / `[이번 단계]` / `[다음 단계]` context, **When** they click the compact step-guide control, **Then** the full continuity guide opens on demand without permanently pushing the chat thread down.

---

### User Story 2 - Unified Centered Layout & Responsive Sidebar Policy (Priority: P2)

As a trainee switching between full-screen (`1920x1200`) and split-screen (`960x1200` alongside an IDE), I want all 10 Streamlit apps to use consistent centered reading width and an intentional sidebar state (`collapsed` for `31`–`33`, responsive `auto` for `34`–`64`) so the browser adapts smoothly to my window size.

**Why this priority**: Prevents wide-screen eye fatigue in full-screen and prevents an open sidebar from crushing the chat pane in half-screen.

**Independent Test**: Inspecting `st.set_page_config` across all 10 Streamlit files confirms unified centered layout and the exact `collapsed` vs `auto` sidebar policy.

**Acceptance Scenarios**:

1. **Given** chat-focused lessons (`31`, `32`, `33`), **When** opened, **Then** the sidebar starts collapsed so conversation takes focus immediately.
2. **Given** workflow-heavy lessons (`34`, `42`, `44`, `52`, `54`, `63`, `64`), **When** opened on full-screen `1920x1200` vs split-screen `960x1200`, **Then** the sidebar is available in full-screen and collapses automatically in narrow split-screen.

---

### User Story 3 - Compact Multimodal Media & Audio Layout (Priority: P3)

As a trainee using food-photo Vision (`54`, `64`) or voice output (`63`, `64`), I want uploaded image previews and inline audio players sized compactly so they never dominate the screen or bury the text response.

**Why this priority**: Unconstrained portrait food photos consume excessive vertical height and push sommelier recommendations off-screen.

**Independent Test**: Uploading a portrait or landscape food image in `54` and `64` renders a compact bounded preview so both the image and the sommelier text/audio response fit comfortably in the viewport.

**Acceptance Scenarios**:

1. **Given** an uploaded food image in `54` or `64` (`st.sidebar`), **When** rendered in the UI, **Then** the preview fits cleanly within the sidebar using `width="stretch"` (no deprecated `use_container_width`) so the sidebar and main thread remain balanced.

---

### Edge Cases

- What happens if `.streamlit/config.toml` is missing or a trainee runs from another directory? Each `.py` script's `st.set_page_config` and compact native widget structure still enforce clean proportions independently.
- What happens to existing 70-column Python source-code width (`005-projector-line-width`)? All edited Streamlit `.py` files MUST continue to obey the <= 70 display-column rule for `1600x1200` projector legibility.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: All 10 Streamlit lesson scripts (`31`, `32`, `33`, `34`, `42`, `44`, `52`, `54`, `63`, `64`) MUST set `layout="centered"` in `st.set_page_config`, with `initial_sidebar_state="collapsed"` for `31`–`33` and `initial_sidebar_state="auto"` for `34`, `42`, `44`, `52`, `54`, `63`, `64`.
- **FR-002**: A project-level `.streamlit/config.toml` MUST configure native `[theme]` typography and spacing (`baseFontSize = 16`, `headingFontSizes = ["1.5rem", "1.25rem", "1.1rem"]`, and compact `paddingTop`/`paddingBottom`) without any custom CSS injection.
- **FR-003**: All 10 Streamlit apps MUST use minimal top-header chrome (compact heading + collapsed step-guide disclosure, including converting `31`'s expanded alert into a collapsed disclosure while keeping `31` minimal) to maximize above-the-fold chat area.
- **FR-004**: Sidebar image previews (`54`, `64`) MUST replace deprecated `use_container_width=True` with `width="stretch"`, and zero `use_container_width` parameters may appear anywhere across the 10 apps.
- **FR-005**: All edited Streamlit `.py` files MUST continue to pass the 70-column projector line-width check, `py_compile -W error`, and `uv run pytest -v`.

### Key Entities

- **Dual-Display Classroom Ergonomics**: `1600x1200` projector (70-column source/docs legibility) paired with `24-inch 1920x1200` trainee monitor (centered ~730px browser chat width, `15px` base typography, responsive sidebar).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of the 10 Streamlit apps (`31`–`64`) implement unified `centered` layout, intentional `collapsed`/`auto` sidebar state, compact top chrome, and zero custom CSS or deprecated `use_container_width`.
- **SC-002**: `.streamlit/config.toml` passes `uv run streamlit config show` with zero warnings and active `baseFontSize = 16` / compact `headingFontSizes`.
- **SC-003**: All 10 Streamlit apps pass `py_compile -W error`, 70-column line-width verification (`0` violations), and `uv run pytest -v` (`45/45` passed).

## Assumptions

- Trainees run `streamlit run` from the repository root (`27_RAG/`) so `.streamlit/config.toml` applies automatically.
- Functional RAG, Vision, and TTS behavior of all 10 Streamlit apps remains unchanged; only structural layout, sizing, typography, and widget placement are adjusted.
