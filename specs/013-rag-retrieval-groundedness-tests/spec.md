# Feature Specification: RAG Similarity Retrieval & Document-Grounded Answer Verification

**Feature Branch**: `013-rag-retrieval-groundedness-tests`  
**Created**: 2026-12-03  
**Status**: Draft  
**Input**: User description: "출력 내용이 진짜로 유사도에 근거한 청크를 모아서 문서에 있는 내용으로 답변했는가를 테스트한 항목이 잘 안보이는데?"

## Clarifications

### Session 2026-12-03

- Q: 이번 테스트 스펙(`013`)에 최신 트렌드인 RAG Triad 3축 분리(Context Relevance · Groundedness · Answer Relevance)와 정량적 검색 지표(`Hit Rate@k`, `Recall@k`) 임계치 검증을 정식 요구사항으로 도입할까요? → A: RAG Triad 3축 분리 및 정량적 검색 지표(`Hit Rate@k`, `Recall@k`) 임계치 게이트를 도입한다.
- Q: 생성 단계(Groundedness / Answer Relevance / 범위 밖 거절) 검증에서 오프라인 CI 안정성과 실제 LLM 종단 검증을 어떻게 조합할까요? (FR-005, FR-006) → A: 오프라인 결정론적 테스트(검색·문맥·녹화 응답 재생) + `@pytest.mark.live_llm` 실제 LLM 종단 검증 2계층으로 구성한다.
- Q: 초급 학습용으로 단순화된 교안 RAG 시스템에 대해 검증 기준의 엄격도와 진단·개선 안내는 어느 수준으로 할까요? → A: 교안 코드의 단순함과 별개로 검증·평가 기법은 업계 표준(RAG Triad + `Hit Rate@k`/`Recall@k` + 환각/근거 이탈 차단) 수준으로 엄격히 적용하고, 검색/근거 실패 시 어느 단계·기법(예: 마크다운 구조 청킹, 카테고리 격리)으로 개선할 수 있는지 진단 정보를 함께 제공한다.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Verify Similarity-Based Top-k Chunk Retrieval (Priority: P1)

As an instructor or curriculum maintainer, I want automated tests that verify semantic similarity ranking and Top-k vector retrieval using the real multilingual embedding model and real curriculum datasets, so that we prove the retrieval step genuinely selects relevant document chunks rather than returning arbitrary or unranked text.

**Why this priority**: Retrieval is the "R" in RAG; if similarity ranking or vector store retrieval fails to surface relevant chunks, downstream LLM answers cannot be grounded in the source documents.

**Independent Test**: Run automated similarity and vector-retrieval tests against real curriculum inputs (car price rows, sample guides, PDF chunks, and English Wine Wiki articles) and confirm relevant chunks score higher and appear in the Top-k results.

**Acceptance Scenarios**:

1. **Given** a query about vehicle pricing and a set of candidate sentences (both vehicle-related and unrelated), **When** semantic similarity scores are computed, **Then** vehicle-related sentences achieve strictly higher similarity scores and rank ahead of unrelated sentences.
2. **Given** indexed curriculum vector stores (tabular car data, uploaded sample documents, PDF guide, and cross-lingual Wine Wiki), **When** domain queries are issued (including Korean queries against English Wine Wiki), **Then** the Top-k retrieved chunks contain the expected factual records and source metadata.

---

### User Story 2 - Verify Context Assembly & Document-Grounded Answers / Refusals (Priority: P2)

As an instructor verifying RAG faithfulness, I want automated tests that confirm retrieved Top-k chunks are assembled into the prompt context and that generated answers cite and reflect facts actually present in those retrieved chunks—while out-of-scope queries are strictly refused—so that we verify RAG answers come from the documents rather than model guessing.

**Why this priority**: Even with working retrieval, a broken prompt wiring or ungrounded LLM call could ignore retrieved chunks or hallucinate answers outside the documents.

**Independent Test**: Execute RAG pipeline queries (both in-scope document queries and out-of-scope queries) against real retrieved contexts and verify that in-scope answers contain specific facts from the retrieved chunks (plus expected source attribution) while out-of-scope answers refuse cleanly.

**Acceptance Scenarios**:

1. **Given** an in-scope question whose factual answer exists inside the retrieved Top-k chunks (e.g., car manufacturer/price, `sample.txt` keywords, `sample.md` wine pairing, or PDF UI/UX principles), **When** the RAG pipeline retrieves context and generates an answer, **Then** the assembled context includes the relevant chunk text and the resulting output accurately reflects facts from those retrieved chunks along with source attribution.
2. **Given** an out-of-scope question whose topic does not exist in any retrieved chunk (e.g., Mars rover fuel specs), **When** the RAG pipeline executes, **Then** the output refuses to fabricate an answer (e.g., stating the information cannot be found in the given document).

---

### User Story 3 - Deterministic Offline Execution & Live Integration Separation (Priority: P3)

As a maintainer running automated checks in both offline/CI environments and live instructor environments, I want offline retrieval and context-grounding tests to run deterministically without external paid API credentials, while live end-to-end LLM groundedness checks remain cleanly runnable when a real provider (cloud or local) is configured.

**Why this priority**: Separating offline deterministic retrieval/context tests from live LLM-dependent checks prevents flaky failures when API keys or quotas are absent, while still enabling full live faithfulness verification.

**Independent Test**: Run the test suite both with standard offline invocation and with live-LLM checks enabled, confirming zero failures and zero mocked lab implementations.

**Acceptance Scenarios**:

1. **Given** an environment without external LLM credentials, **When** offline retrieval, similarity ranking, context-assembly, and recorded-response grounding tests run, **Then** 100% of offline tests pass deterministically.
2. **Given** a configured LLM provider (Groq or local Ollama), **When** live RAG groundedness and refusal tests run, **Then** real end-to-end responses are verified against retrieved document facts with zero failures.

---

### Edge Cases

- **Semantic Paraphrasing (No Exact Keyword Match)**: Queries phrased differently from document wording (e.g., "가격이 얼마인지" vs "출고 금액", or Korean query against English Wine Wiki) MUST still retrieve the semantically matching chunk via embedding similarity.
- **Empty or Unrelated Context**: When retrieved documents do not contain the requested fact, the grounding instruction MUST prevent hallucinated facts and trigger refusal.
- **Cross-Category Isolation**: When retrieving from a specific category collection, chunks from other categories MUST NOT leak into the assembled context or answer.
- **First-Run vs. Existing Index State**: Tests MUST remain deterministic whether run against freshly created temporary stores or existing workspace collections.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Automated tests MUST verify that semantic similarity calculation ranks relevant curriculum sentences strictly higher than unrelated sentences using the real local embedding model.
- **FR-002**: Automated tests MUST evaluate the **Context Relevance** leg of the RAG Triad by measuring quantitative retrieval metrics (`Hit Rate@k == 1.0` and `Recall@k >= 0.8` on a golden query set, plus category-isolation negative/scoping checks) across curriculum stores (tabular car prices, uploaded multi-format documents, category-isolated collections, and cross-lingual English Wine Wiki).
- **FR-003**: Automated tests MUST evaluate **Groundedness / Faithfulness** and **Answer Relevance** separately from retrieval—verifying that retrieved Top-k chunks are assembled into the prompt context and that generated answers directly address the query using facts present in those retrieved chunks (along with source attribution), rather than unrelated or fabricated text.
- **FR-004**: Automated tests MUST verify that out-of-scope queries—where retrieved chunks lack the requested fact—produce a refusal response without fabricating facts.
- **FR-005**: Offline deterministic tests (similarity ranking, `Hit Rate@k`/`Recall@k` vector retrieval, category-isolation negative checks, context assembly, and recorded real-response cassette replay for Groundedness/Answer Relevance/refusal) MUST pass without requiring external paid API credentials.
- **FR-006**: Live end-to-end RAG groundedness tests (invoking real configured cloud/local LLM providers against retrieved chunks) MUST be separated via an explicit test marker (e.g., `@pytest.mark.live_llm`) so they execute on demand when credentials/providers are present and skip cleanly when absent, without mocking lab code.
- **FR-007**: All existing repository tests (`71` tests) and strict bytecode compilation MUST continue to pass with zero regressions.
- **FR-008**: Evaluation assertions MUST strictly reject absurd or ungrounded outputs (hallucinations, empty retrievals, cross-category leaks) rather than relaxing thresholds to match beginner code, and failure/diagnostic outputs MUST clearly indicate which RAG Triad leg (`Context Relevance`, `Groundedness`, or `Answer Relevance`) failed and which curriculum upgrade path addresses it.

### Key Entities

- **Retrieval Grounding Case**: A verifiable test scenario pairing a user query, a real document corpus, expected Top-k retrieved chunk facts/metadata, and expected answer grounding or refusal criteria.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Automated tests verify real similarity ranking (`100%` of tested relevant-vs-unrelated pairs rank in expected order) and meet quantitative retrieval gates (`Hit Rate@k == 1.0`, `Recall@k >= 0.8`, `0` cross-category leaks) across at least `4` curriculum data domains.
- **SC-002**: Automated tests verify RAG Triad separation—context assembly, document-grounded answers (**Groundedness** + **Answer Relevance**), and out-of-scope refusals—with `0` failures.
- **SC-003**: All existing tests (`71`) plus the newly added retrieval & groundedness tests pass in the workspace suite with `0` skipped offline assertions and `0` regressions.

## Assumptions

- Local `BAAI/bge-m3` embeddings are already cached in this workspace and available offline on CPU.
- Live LLM groundedness tests can run against the workspace's configured `.env` (`Groq` or local `Ollama`), while offline tests remain independent of external API availability.
