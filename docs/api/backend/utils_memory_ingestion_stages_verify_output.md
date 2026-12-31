# `utils.memory_ingestion.stages.verify_output`

<small>`utils/memory_ingestion/stages/verify_output.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/stages/verify_output.py)</small>

**`_BLOCKING_CREATE_UNCERTAINTIES`** = `{'weak_evidence', 'inferred_not_stated', 'unsupported_by_existing_state'}`

**`_GROUNDING_STOPWORDS`** = `{'a', 'about', 'an', 'and', 'are', 'at', 'for', 'from', 'has', 'have', 'her', 'his', 'i', 'in', 'is', 'it', 'me', 'my', `

**`_FIRST_PERSON_RE`** = `re.compile("\\b(i|i['’]m|i['’]ve|i['’]d|i['’]ll|me|my|mine|we|we['’]re|we['’]ve|we['’]d|we['’]ll|our|ours)\\b")`


## Functions

### `verify_output(output: MemoryPipelineOutput) -> list[LintResult]`

## Internal functions

### `_check_confidence_contradiction(output: MemoryPipelineOutput) -> list[LintResult]`

Flag high-confidence units that claim 'inferred_not_stated' — a contradiction.

### `_check_grounding(output: MemoryPipelineOutput) -> list[LintResult]`

Warn when canonical_text / memory text is not substantiated by evidence quotes.

### `_check_near_duplicates(output: MemoryPipelineOutput) -> list[LintResult]`

Flag pairs of event frames whose canonical_texts are nearly identical (edit distance < 3).

### `_meaningful_words(text: str) -> set[str]`

### `_check_active_create_guardrails(output: MemoryPipelineOutput) -> list[LintResult]`

Error when an active create bypasses uncertainty, quote, or speaker guardrails.

### `_has_self_report_evidence(evidence_spans: list[EvidenceSpan]) -> bool`

### `_lint(severity: str, code: str, message: str, frame_id: str | None = None, decision_id: str | None = None, mutation_id: str | None = None) -> LintResult`
