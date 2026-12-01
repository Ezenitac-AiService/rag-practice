# Feature Specification: Step-by-Step RAG Curriculum

**Feature Branch**: `001-step-by-step-rag-curriculum`

**Created**: 2026-12-01

**Status**: Draft

**Input**: User description: "교안이 처음부터 완성형이야, 청킹, 임베딩, 유사도, 벡터db, 이 요소들을 모두 모아 rag 이렇게 수업을 단계적으로 해야 할거 같아, 리서치하고 타당성 검토하고, 교안 작성 계획을 위한 스펙을 작성해줘"

## Clarifications

### Session 2026-12-01

- Q: Which sequential lesson progression should the RAG curriculum follow? → A: Motivation & Concept-First order (Option A): (1) Environment Setup & Baseline LLM ("Why RAG?"), (2) Document Loading & Chunking, (3) Embedding, (4) Similarity (small-scale direct comparison), (5) Vector Database (storage & top-k retrieval), and (6) Capstone End-to-End RAG Integration (tabular data followed by PDF Q&A) *(capstone split into Lessons 6 & 7 in Q3 below)*.
- Q: What deliverable format and legacy file handling should the curriculum use? → A: Option A with legacy backup: Reorganize into sequentially numbered Python lab scripts paired with a Korean learner roadmap/guide (`README.md`), while preserving the original starter files (`01_settings.py`, `02_RAG.py`, `03_PDF_RAG.py`) inside a dedicated backup folder.
- Q: Should Capstone End-to-End RAG be split into separate Tabular RAG and PDF RAG lessons? → A: Split into 7 stages (Option A): Lesson 6 covers structured/tabular data RAG with preset questions, and Lesson 7 covers multi-page PDF interactive Q&A RAG.
- Q: How should Lesson 1 handle missing external LLM API credentials? → A: Option A with 2-way LLM support: Lesson 1 always completes local environment checks first, and the LLM baseline/capstone stages support a 2-way provider setup—local Ollama (`gemma4:e4b`) as well as cloud Groq API—falling back gracefully with a beginner-friendly setup guide if neither is configured.
- Q: How should pre-existing generated vector DB folders (`faiss_car_prices/`, `chroma_db/`) be handled? → A: Option A: Move pre-existing generated vector DB directories (`faiss_car_prices/`, `chroma_db/`) into the dedicated backup folder alongside the original starter scripts so learners observe fresh vector DB creation on first run.
- Q: How should the 2-way LLM provider priority and switching work? → A: Option A with rate-limit fallback: Support explicit provider selection via configuration, defaulting to cloud Groq API when a key is configured and falling back automatically to local Ollama (`gemma4:e4b`) when the Groq key is absent OR when Groq free-tier per-minute/per-day request or token limits are reached.
- Q: Should the 2-way LLM selection and fallback logic live in a shared helper module or inline in each script? → A: Progressive extraction: Implement the 2-way LLM setup inline in Lesson 1 where it first appears so beginners see how it works, then extract it into a shared, test-first verified helper module for Lessons 6 and 7.
- Q: Should the curriculum stop at the baseline stack or include a follow-up stage introducing modern trend upgrades? → A: Expand to 8 stages: Deliver the baseline stack in Lessons 1–7 first, then add Lesson 8 demonstrating modern RAG improvements (structure-aware Markdown PDF parsing and Korean-optimized retrieval/chunking) so learners can contrast baseline vs. modern approaches.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Progressive Single-Concept Lab Modules (Priority: P1)

As a vocational training instructor teaching non-CS-major beginners (high school diploma or above),
I want the RAG curriculum split into standalone, sequential lessons—(1) Environment Setup &
Baseline LLM ("Why RAG?"), (2) Document Loading & Chunking, (3) Embedding, (4) Similarity, and
(5) Vector Database—so that learners first experience why an ungrounded LLM fails on private data
and then master one building block at a time without cognitive overload.

**Why this priority**: Currently, the curriculum jumps directly from environment setup into a
complete end-to-end RAG application, forcing beginners to simultaneously absorb text splitting,
numeric vector conversion, similarity scoring, database storage, prompt templating, and LLM
orchestration. Establishing motivation first and isolating each building block is essential for
beginner comprehension.

**Independent Test**: Each standalone lesson (Baseline LLM, Document Loading & Chunking, Embedding,
Similarity, Vector Database) can be run and reviewed independently by a learner, producing clear,
inspectable intermediate outputs (e.g., baseline LLM gap on private facts, split text segments,
numeric vector dimensions, similarity scores, and retrieved top-k passages) without requiring later
stages.

**Acceptance Scenarios**:

1. **Given** a beginner learner starting the course, **When** they complete Environment Setup &
   Baseline LLM, **Then** they verify their local environment and observe an ungrounded LLM failing
   or guessing on private/domain-specific questions, establishing why RAG is needed.
2. **Given** a learner who understands why RAG is needed, **When** they complete Document Loading &
   Chunking, **Then** they load a sample document, split it into overlapping segments, and inspect
   the resulting chunk count and boundaries without needing embeddings or a database.
3. **Given** a learner who understands chunking, **When** they complete the Embedding lesson,
   **Then** they convert short sample sentences into numeric vectors and observe vector dimensions
   and values in plain terms.
4. **Given** a learner who understands embeddings, **When** they complete the Similarity lesson,
   **Then** they compare a query against a small set of candidate sentences directly in memory,
   observe quantitative similarity scores, and see why semantically related sentences rank higher
   even without matching keywords.
5. **Given** a learner who understands similarity, **When** they complete the Vector Database
   lesson, **Then** they store embedded chunks, persist them locally, and retrieve the top-k most
   relevant passages for a question without invoking a generative model yet.

---

### User Story 2 - Capstone End-to-End RAG Integration & Modern Upgrade (Priority: P2)

As a learner who has completed the five foundational lessons, I want a progressive capstone
sequence—(6) structured/tabular data RAG, (7) interactive multi-page PDF RAG on the baseline
stack, and (8) a modern-trend upgrade applying structure-aware Markdown parsing and improved
chunking/embedding—so I can first master the classic pipeline and then see how modern tools fix
real-world Korean PDF retrieval limitations.

**Why this priority**: Once individual concepts are understood, learners need to see how the parts
compose into a practical application and why modern RAG improvements matter. Separating tabular
RAG, baseline PDF RAG, and modern-trend PDF RAG preserves gradual difficulty scaling.

**Independent Test**: After completing the five foundational lessons, a learner can execute Lessons
6, 7, and 8 independently and verify grounded answers, out-of-scope refusals, and improved
structural chunking in Lesson 8.

**Acceptance Scenarios**:

1. **Given** a learner who completed the building-block lessons, **When** they run the structured
   data RAG lesson, **Then** they can trace how a user question flows through retrieval, context
   formatting, and grounded answer generation.
2. **Given** a learner ready for real-world documents, **When** they run the baseline PDF RAG
   lesson, **Then** they can load a multi-page document, split it into chunks, store it in a
   persistent vector database, and interactively ask questions answered strictly from the document
   context.
3. **Given** a learner who completed the baseline PDF RAG lesson, **When** they run the modern
   upgrade lesson (Lesson 8), **Then** they observe structure-aware Markdown extraction and
   header-based chunking that preserves headings and tables compared to plain text splitting.

---

### User Story 3 - Beginner-Friendly Explanations and Authentic Execution (Priority: P3)

As a non-CS-major trainee studying the updated lab materials, I want every lab file to contain
clear, friendly Korean comments explaining what each step does and why it is needed—alongside
real, working executions rather than fake outputs—so I can study and reproduce the lessons
reliably on my own.

**Why this priority**: Non-CS-major learners rely heavily on readable inline explanations and
authentic runtime behavior to build accurate mental models and troubleshoot their own work.

**Independent Test**: An instructor or reviewer can inspect any updated lesson file and confirm
that technical terms are explained in plain Korean comments, existing typos or misleading setup
instructions are corrected, and every exercise runs against real inputs and real workflows.

**Acceptance Scenarios**:

1. **Given** any updated lesson script, **When** a non-CS-major learner reads the code, **Then**
   every major block includes specific, friendly Korean comments explaining both the purpose and any
   unavoidable technical terms in plain language.
2. **Given** an updated lesson or verification suite, **When** executed in a configured environment,
   **Then** the lesson runs real data-processing and retrieval workflows without hardcoded fake
   answers or bypassed logic.

---

### Edge Cases

- What happens when a learner runs a lesson without an external cloud API credential configured, or hits cloud free-tier rate limits?
  Core local building-block lessons (Document Loading & Chunking, Embedding, Similarity, Vector
  Database) MUST still run locally without external paid API calls. Lesson 1 MUST always complete
  local environment verification first. LLM-invoking stages (Lesson 1 baseline demo and Lessons
  6–8 capstone RAG) MUST support explicit provider selection, defaulting to cloud Groq API when
  configured and falling back automatically to local Ollama (`gemma4:e4b`) when the Groq key is
  missing or when Groq free-tier per-minute/per-day request or token limits are exceeded, printing a
  clear, beginner-friendly setup message only if neither provider is available.
- What happens when a source document is missing, empty, or produces zero non-whitespace chunks?
  The lesson MUST handle empty or missing inputs gracefully with a clear message rather than
  crashing with an opaque stack trace.
- What happens when a learner asks a question whose answer does not exist in the indexed
  documents? The RAG prompt and capstone lesson MUST instruct the system to state that the
  information is not available rather than fabricating an answer.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The curriculum MUST be structured into eight sequential, single-concept lessons
  ordered as: (1) Environment Setup & Baseline LLM ("Why RAG?"), (2) Document Loading & Chunking,
  (3) Embedding, (4) Similarity (small-scale direct comparison), (5) Vector Database (storage &
  top-k retrieval), (6) Structured/Tabular Data RAG, (7) Interactive Baseline PDF Document Q&A RAG,
  and (8) Modern-Trend PDF RAG Upgrade (structure-aware Markdown parsing & header-based chunking).
- **FR-002**: Each foundational lesson (Lessons 1 through 5) MUST isolate its target concept so it
  can be executed and understood independently before moving to the next stage.
- **FR-003**: Each lesson MUST include clear, inspectable console output showing intermediate
  artifacts (e.g., chunk boundaries, vector dimensions, similarity rankings, retrieved passages)
  so learners can observe what happens at each step.
- **FR-004**: Original starter files (`01_settings.py`, `02_RAG.py`, `03_PDF_RAG.py`) and
  pre-existing generated vector store directories (`faiss_car_prices/`, `chroma_db/`) MUST be
  moved to a dedicated backup folder, while the active curriculum MUST be delivered as eight
  sequentially numbered runnable scripts accompanied by a Korean learner roadmap guide (`README.md`)
  free of setup typos or contradictory instructions.
- **FR-005**: Every lesson MUST pair English code syntax and identifiers with specific, friendly,
  beginner-accessible Korean comments that explain *why* each step exists and define unavoidable
  technical terms inline.
- **FR-006**: All lab implementations MUST execute authentic workflows using real inputs and
  datasets without mock implementations, hardcoded outputs, or test-bypass workarounds.
- **FR-007**: Short sequential lesson scripts MAY be verified by executing them and inspecting real
  output, while any modular or multi-step lab modules MUST include test-first automated verification
  (with recorded real-response replay permitted only for test cost/stability management per project
  governance).
- **FR-008**: Each lesson MUST clearly link backward to what was learned in the previous step and
  forward to why the next step is needed, reinforcing the end-to-end mental model.
- **FR-009**: LLM-invoking lessons (Lessons 1, 6, 7, and 8) MUST support explicit provider
  selection, defaulting to cloud Groq API when configured and falling back automatically to local
  Ollama (`gemma4:e4b`) when credentials are missing or Groq free-tier per-minute/per-day request
  or token limits are exceeded. This 2-way provider logic MUST appear inline in Lesson 1 on first
  introduction and be reused via a shared, test-first verified module in Lessons 6, 7, and 8.
- **FR-010**: All lessons MUST handle missing or empty source inputs gracefully with clear Korean
  messages, and capstone RAG lessons (Lessons 6, 7, and 8) MUST include at least one out-of-scope
  query demonstrating grounded refusal instead of fabricated answers.

### Key Entities

- **Curriculum Lesson**: A numbered, self-contained instructional unit representing one stage of
  the RAG learning progression, with a defined learning objective, input data, runnable code,
  Korean pedagogical comments, and expected observable output.
- **Document Chunk**: A bounded segment of source text created during splitting, characterized by
  chunk size, overlap, and source metadata.
- **Embedding Vector**: A fixed-length numeric representation of a text chunk or query used to
  capture semantic meaning.
- **Similarity Score**: A quantitative measure comparing two embedding vectors to rank semantic
  closeness.
- **Vector Store Collection**: A persisted local index of document chunks and their embedding
  vectors supporting top-k retrieval.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of the eight progressive RAG stages (Baseline LLM motivation, Document Loading &
  Chunking, Embedding, Similarity, Vector Database, Structured Data RAG, Interactive Baseline PDF
  RAG, and Modern-Trend PDF RAG Upgrade) are covered in distinct, sequentially numbered lessons
  rather than combined into a monolithic starter script.
- **SC-002**: Learners can execute and observe concrete intermediate output from each of the five
  foundational lessons independently within 5 minutes per lesson on a standard training PC
  (excluding one-time initial model downloads).
- **SC-003**: 100% of updated lesson files contain zero unresolved setup typos or contradictory
  instructions and include plain-Korean inline explanations for every major processing step.
- **SC-004**: 100% of capstone RAG lessons demonstrate grounded question-answering on real sample
  datasets (tabular and PDF) and explicitly refuse to fabricate answers for at least one
  out-of-scope query per lesson.
- **SC-005**: 100% of lessons pass their designated verification gate (direct execution inspection
  for short procedural lessons; automated test suite for modular components) without mocks or
  hardcoded answers in lab code.

## Assumptions

- Target learners have completed basic Python syntax (variables, lists, functions, loops) and
  have a standard training workstation capable of running local Python environments.
- Local execution for foundational lessons (Chunking, Embedding, Similarity, Vector Database) is
  feasible on CPU-only training machines without requiring paid cloud API keys; local Ollama
  (`gemma4:e4b`) serves as an offline/rate-limit fallback for machines with sufficient memory (~6–10 GB).
- Existing sample datasets in the repository (tabular vehicle price data and Korean government
  PDF guidelines) remain available as authentic instructional inputs.
- Detailed library selections, 2-way LLM provider configuration (local Ollama `gemma4:e4b` and cloud
  Groq API), file naming conventions, and test tooling will be determined in the subsequent
  `/speckit-plan` phase based on evidence-based research.
