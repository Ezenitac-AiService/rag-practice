# RAG 품질 검증 및 카세트 운영 가이드

이 문서는 `27_RAG` 교안의 검색 품질과 답변 근거성을 검증하는 **2계층 테스트 체계**(오프라인 CI + 실시간 LLM) 운영 방법과, 오프라인 카세트(`tests/fixtures/rag_grounding_cassettes.json`)를 안전하게 갱신하는 절차를 안내합니다.

```mermaid
flowchart LR
    A["실시간 LLM 검증 (-m live_llm)"] --> B["응답 기록 및 비밀정보 제거"]
    B --> C["카세트 JSON 스키마 반영"]
    C --> D["오프라인 CI 재생 검증 (-m 'not live_llm')"]
```

## 1. 2계층 자동 검증 실행 방법

### 오프라인 CI 계층 (외부 API 키 불필요)

실제 로컬 임베딩(`BAAI/bge-m3`), 실제 데이터셋(`car_prices.xlsx`, `data/samples/`, `data/wine_wiki_articles.json`), 그리고 녹화된 카세트 응답으로 검색 지표(`Hit Rate@k`, `Recall@k`)와 RAG Triad 근거성을 결정론적으로 검증합니다.

```bash
uv run pytest tests/test_rag_eval.py tests/test_rag_grounding.py -m "not live_llm" -v
```

### 실시간 LLM 종단 간 검증 계층

`.env`에 `GROQ_API_KEY`가 설정되어 있거나 로컬 Ollama 서버가 실행 중일 때, 실제 검색된 Top-k 문맥을 프롬프트에 넣어 LLM을 호출하고 **근거성**과 **범위 밖 거절**을 함께 검증합니다.

```bash
uv run pytest tests/test_rag_grounding.py -m live_llm -v
```

## 2. 카세트 갱신 절차 (`tests/fixtures/rag_grounding_cassettes.json`)

프롬프트 템플릿(`rag_helpers/rag_utils.py`)이나 기본 모델이 크게 바뀐 경우, 아래 순서로 카세트를 점검·갱신합니다.

1. **실시간 종단 검증 선행**: `uv run pytest tests/test_rag_grounding.py -m live_llm -v` 명령이 통과하는지 먼저 확인합니다.
2. **실제 응답 기록**: 동일한 질문과 검색 문맥으로 얻은 실제 LLM 답변 텍스트만 `tests/fixtures/rag_grounding_cassettes.json`의 `cases` 항목에 반영합니다.
3. **스키마 필드 유지**: 각 케이스는 `id`, `domain`, `query`, `context_excerpt`, `answer`, `required_facts`, `is_refusal`, `upgrade_hint` 필드를 유지해야 합니다.
4. **비밀정보 제거(Secret Scrubbing) 체크리스트**:
   - API 키(`GROQ_API_KEY`, 토큰 문자열 등)가 포함되어 있지 않은지 확인합니다.
   - 개인 식별 정보(PII)나 로컬 사용자 절대 경로가 포함되어 있지 않은지 확인합니다.
5. **오프라인 재생 검증**: 수정 후 아래 명령으로 오프라인 카세트 테스트와 전체 회귀 테스트가 모두 통과하는지 확인합니다.

```bash
uv run pytest tests/test_rag_grounding.py -m "not live_llm" -v
uv run pytest -m "not live_llm" -v
```
