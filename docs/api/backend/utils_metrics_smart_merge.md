# `utils.metrics_smart_merge`

<small>`utils/metrics_smart_merge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/metrics_smart_merge.py)</small>

Smart-merge telemetry: fold decisions, refresh, audit, and ancestor flatten.

Split out of ``utils.metrics`` so that module stays under its size budget;
``utils.metrics`` re-exports every public name, so existing imports keep
working. Same convention: bounded label vocabularies, never labeled by uid,
and ``record_*`` helpers never raise.

**`CONVERSATION_SMART_MERGE_LABELS`** = `{'mode': frozenset({'shadow', 'merge'}), 'decision': frozenset({'merge', 'keep', 'skip'}), 'gap_bucket': frozenset({'2_5`

**`CONVERSATION_SMART_MERGE_REASONS`** = `frozenset({'not_eligible_source', 'not_capture_end', 'conversation_not_eligible', 'user_managed', 'wake_word', 'no_prede`

**`CONVERSATION_SMART_MERGE_REFRESH_OUTCOMES`** = `frozenset({'refreshed', 'fenced', 'lease_busy', 'failed'})`

**`CONVERSATION_SMART_MERGE_DECISION_TOTAL`** = `_reuse_or_create(Counter, 'omi_conversation_smart_merge_decision_total', 'Smart-merge decisions for finished conversatio`

**`CONVERSATION_SMART_MERGE_SCORE`** = `_reuse_or_create(Histogram, 'omi_conversation_smart_merge_score', 'Jev P(same occasion) for smart-merge candidate pairs,`

**`CONVERSATION_SMART_MERGE_REFRESH_TOTAL`** = `_reuse_or_create(Counter, 'omi_conversation_smart_merge_refresh_total', 'Survivor refreshes after a smart merge by outco`

**`CONVERSATION_SMART_MERGE_AUDIT_OUTCOMES`** = `frozenset({'written', 'disabled', 'skipped_gate', 'skipped_invalid', 'skipped_error', 'unknown'})`

**`CONVERSATION_SMART_MERGE_SURVIVOR_AGE_BUCKETS`** = `frozenset({'lt_1h', 'lt_24h', 'lt_7d', 'gte_7d', 'unknown'})`

**`CONVERSATION_SMART_MERGE_AUDIT_TOTAL`** = `_reuse_or_create(Counter, 'omi_conversation_smart_merge_audit_total', 'Audit siblings for committed smart-merge absorbs `

**`CONVERSATION_SMART_MERGE_SURVIVOR_DELETED_TOTAL`** = `_reuse_or_create(Counter, 'omi_conversation_smart_merge_survivor_deleted_total', 'Purged smart-merge survivors by age si`

**`SMART_MERGE_FLATTEN_OUTCOMES`** = `frozenset({'absorbed', 'rejected'})`

**`SMART_MERGE_FLATTEN_REASONS`** = `frozenset({'none', 'flatten_ancestor_invalid', 'flatten_ancestor_user_managed', 'flatten_ancestor_cap', 'flatten_content`

**`OMI_CONVERSATION_SMART_MERGE_FLATTEN_TOTAL`** = `_reuse_or_create(Counter, 'omi_conversation_smart_merge_flatten_total', 'Smart-merge ancestor flatten outcomes by bounde`

**`MERGE_PROCESSING_STAGE`** = `_reuse_or_create(Counter, 'omi_conversation_merge_processing_stage_total', 'Committed smart absorbs by processing stage `


## Functions

### `record_conversation_smart_merge(*, mode: str, decision: str, reason: str, gap_seconds: float | None = None, p_same: float | None = None) -> None`

Never raises: observability must not change a finalization outcome.

### `record_conversation_smart_merge_refresh(outcome: str) -> None`

Never raises: observability must not change a finalization outcome.

### `record_conversation_smart_merge_audit(outcome: str) -> None`

Never raises: observability must not change a finalization outcome.

### `record_conversation_smart_merge_survivor_deleted(age_bucket: str) -> None`

Never raises: observability must not change a deletion outcome.

### `record_smart_merge_flatten(outcome: str, reason: str) -> None`

Never raises: observability must not change a merge outcome.

### `record_merge_processing_stage(before_notes: bool, donor_notes: bool | None) -> None`

Receipts distinguish actual rich-note waste from completed raw/minimum rows.

## Internal functions

### `_reuse_or_create(factory, name: str, documentation: str, labelnames: list[str], **kwargs)`

Module-reload-safe collector: reuse only an identical registration, else raise.

### `_smart_merge_gap_bucket(gap_seconds: float | None) -> str`
