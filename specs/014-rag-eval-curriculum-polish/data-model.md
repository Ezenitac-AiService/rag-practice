# Data Model: Self-Evaluation & Cassette Maintenance

## 1. `SelfEvaluationPreset` (UI Sample Presets in Step 33)

| Field | Type | Description |
| --- | --- | --- |
| `label` | `str` | Korean preset label shown in selectbox (e.g., `"정상 근거 답변 예시"`, `"환각(숫자 왜곡) 실패 예시"`, `"범위 밖 질문 거절 예시"`) |
| `mode` | `str` | `"grounded"` or `"refusal"` |
| `context` | `str` | Sample retrieved context text |
| `answer` | `str` | Sample answer text to evaluate |
| `required_facts` | `list[str]` | Required fact tokens for `"grounded"` mode (`[]` for `"refusal"`) |
| `upgrade_hint` | `str` | Korean curriculum upgrade guidance shown on Triad failure |

## 2. `GroundingCheckResult` (Reused from `rag_helpers.rag_eval`)

- `passed: bool`
- `failed_leg: str | None` (`"Context Relevance"`, `"Groundedness"`, `"Answer Relevance"`)
- `diagnosis: str` (Plain-Korean explanation + `[개선 안내]`)
