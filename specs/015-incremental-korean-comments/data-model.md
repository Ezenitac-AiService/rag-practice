# Data Model: Incremental Stage Commentary Rules

## 1. `ConceptFirstAppearance`

| Field | Type | Rule |
| --- | --- | --- |
| `concept_name` | `str` | Distinct library API, RAG pattern, or intermediate Python idiom (`:=`, `@dataclass`, decorator) |
| `first_stage_file` | `str` | Canonical lesson filename where the concept is explained in detail |
| `explanation_depth` | `str` | `"detailed"` on first appearance; `"pointer"` (`<filename> 참고`) or omitted on later stages |

## 2. `CommentLineConstraint`

- **Max line length**: `<= 79` characters per `#` comment line (`SC-001`, `SC-002`).
- **Language**: Plain Korean for learner-facing `#` comments; English syntax, identifiers, and docstrings preserved (`Constitution V`).
