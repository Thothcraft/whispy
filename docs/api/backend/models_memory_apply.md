# `models.memory_apply`

<small>`models/memory_apply.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_apply.py)</small>

**`_GRAPH_PREDICATE_RE`** = `re.compile('^[a-z][a-z0-9]*(?:_[a-z0-9]+)*$')`

**`_PATCH_MUTATION_IDENTITY_EXCLUDED_KEYS`** = `{'schema_version', 'patch_id', 'packet_id', 'run_id', 'observed_head_commit_id', 'idempotency_key', 'decision', 'result_`


## class `ApplyStatus(str, Enum)`

- **`committed`** = `'committed'`
- **`idempotent_skip`** = `'idempotent_skip'`
- **`retryable_head_mismatch`** = `'retryable_head_mismatch'`
- **`generation_mismatch`** = `'generation_mismatch'`
- **`source_not_active`** = `'source_not_active'`
- **`target_not_active`** = `'target_not_active'`
- **`payload_mismatch`** = `'payload_mismatch'`
- **`invalid_patch`** = `'invalid_patch'`

## class `WriterMode(str, Enum)`

Authoritative memory-writer state for one user.

Transition modes are deliberate stop-the-world fences for ordinary memory
writers.  Account deletion and privacy enforcement are separate
authorities and must not be routed through this admission state.

- **`compatibility`** = `'compatibility'`
- **`transitioning_to_ledger`** = `'transitioning_to_ledger'`
- **`ledger`** = `'ledger'`
- **`transitioning_to_compatibility`** = `'transitioning_to_compatibility'`

## class `MemoryWriterClass(str, Enum)`

- **`compatibility`** = `'compatibility'`
- **`ledger`** = `'ledger'`
- **`user`** = `'user'`

## class `WriterAdmissionError(RuntimeError)`

The requested writer class is not admitted by the current control mode.

## class `MemoryOutboxEventType(str, Enum)`

- **`projection_sync`** = `'projection_sync'`
- **`vector_sync`** = `'vector_sync'`
- **`export_sync`** = `'export_sync'`
- **`delete_sync`** = `'delete_sync'`

## class `MemoryOutboxStatus(str, Enum)`

- **`pending`** = `'pending'`
- **`processing`** = `'processing'`
- **`delivered`** = `'delivered'`
- **`retryable_failure`** = `'retryable_failure'`
- **`dead_letter`** = `'dead_letter'`

## class `MemoryControlState(BaseModel)`

- **`uid`** = `str`
- **`head_commit_id`** = `str`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
- **`writer_mode`** = `WriterMode`
- **`writer_epoch`** = `int`
- **`writer_transition_owner`** = `Optional[str]`
- **`ledger_migration_migrated_count`** = `int`
- **`ledger_migration_adjudicated_count`** = `int`
- **`commit_sequence`** = `int`
- **`projection_watermark_commit_id`** = `Optional[str]`
- **`projection_watermark_sequence`** = `int`
- **`vector_watermark_commit_id`** = `Optional[str]`
- **`last_promotion_run_at`** = `Optional[datetime]`
- **`last_consolidation_run_at`** = `Optional[datetime]`
- **`legacy_backfill_processed_count`** = `int`
- **`legacy_backfill_source_fingerprint`** = `Optional[str]`
- **`legacy_backfill_completed_at`** = `Optional[datetime]`
- **`updated_at`** = `datetime`

### `validate_required_nonblank(cls, value: str) -> str`

`@field_validator('uid', 'head_commit_id')` `@classmethod`

### `validate_nonnegative(cls, value: int) -> int`

`@field_validator('account_generation', 'source_generation', 'writer_epoch', 'ledger_migration_migrated_count', 'ledger_migration_adjudicated_count', 'commit_sequence', 'projection_watermark_sequence', 'legacy_backfill_processed_count')` `@classmethod`

### `validate_writer_epoch_is_an_integer(cls, value: Any) -> Any`

`@field_validator('writer_epoch', mode='before')` `@classmethod`

### `validate_writer_transition_owner(self) -> 'MemoryControlState'`

`@model_validator(mode='after')`

### `coerce_timezone_aware(cls, value: Optional[datetime]) -> Optional[datetime]`

`@field_validator('last_promotion_run_at', 'last_consolidation_run_at', 'legacy_backfill_completed_at', 'updated_at')` `@classmethod`

### `next_commit_id(self, operation_id: str) -> str`

### `advance_head(self, commit_id: str) -> 'MemoryControlState'`

### `advance_projection_watermark(self, event: 'MemoryOutboxEvent') -> 'MemoryControlState'`

## class `MemoryOutboxEvent(BaseModel)`

- **`event_id`** = `str`
- **`uid`** = `str`
- **`event_type`** = `MemoryOutboxEventType`
- **`status`** = `MemoryOutboxStatus`
- **`commit_id`** = `str`
- **`parent_commit_id`** = `str`
- **`commit_sequence`** = `int`
- **`memory_id`** = `Optional[str]`
- **`operation_id`** = `str`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
- **`payload`** = `Dict[str, Any]`
- **`available_at`** = `datetime`
- **`attempt_count`** = `int`

### `validate_nonblank(cls, value: str) -> str`

`@field_validator('event_id', 'uid', 'commit_id', 'operation_id')` `@classmethod`

## class `ApplyResult(BaseModel)`

- **`status`** = `ApplyStatus`
- **`control_state`** = `MemoryControlState`
- **`operation`** = `MemoryOperation`
- **`memory_items`** = `List[MemoryItem]`
- **`graph_assertions`** = `List[MemoryGraphAssertion]`
- **`outbox_events`** = `List[MemoryOutboxEvent]`
- **`reason`** = `Optional[str]`

## Functions

### `require_writer_admitted(control: 'MemoryControlState', writer_class: MemoryWriterClass, *, allow_ledger_migration: bool = False) -> None`

Raise unless the writer owns the stable mode or explicit migration seam.

### `build_patch_mutation_identity(patch_payload: Dict[str, Any]) -> Dict[str, Any]`

Return every item-affecting patch field not already in the base operation digest.

### `memory_content_hash(*, content: Optional[str], evidence_ids: List[str]) -> str`

### `apply_long_term_patch_transaction(*, control_state: MemoryControlState, operation: MemoryOperation, patch_payload: Dict[str, Any]) -> ApplyResult`

Pure transaction skeleton for Milestone 3.

Production Firestore integration must perform these reads/writes atomically:
control head/generations, operation journal status, memory item mutation, and outbox append.

### `memory_item_outbox_events(items, operation, control_state, next_control, commit_id)`

Shared projection/vector intents for canonical applies and Review reversal.

## Internal functions

### `_event_id(event_type: MemoryOutboxEventType, commit_id: str, memory_id: Optional[str], operation_id: str) -> str`

### `_canonical_mutation_identity_value(value: Any) -> Any`

### `_deterministic_materialized_memory_id(*, uid: str, patch: DurableMemoryPatch, commit_id: str) -> str`

### `_valid_graph_enrichment_receipt(raw_receipt: Any, *, operation: MemoryOperation, existing_item: MemoryItem, control_state: MemoryControlState, graph_plan: Optional[PromotionGraphPlan]) -> bool`

Validate the persisted receipt before allowing a graph-only LTM mutation.

### `_processing_state_for_promotion(promotion: Optional[Dict[str, Any]], *, fallback: ProcessingState) -> ProcessingState`

### `_materialize_memory_item(*, uid: str, patch: DurableMemoryPatch, evidence: List[MemoryEvidence], commit_id: str, sequence: int, account_generation: int, promotion: Optional[Dict[str, Any]] = None) -> MemoryItem`

### `_resolved_update_content(existing: MemoryItem, patch: DurableMemoryPatch) -> Optional[str]`

Preserve existing content when patch omits or blanks memory_text.

### `_apply_update_memory_item(*, existing: MemoryItem, patch: DurableMemoryPatch, evidence: List[MemoryEvidence], commit_id: str, sequence: int, promotion_audit: Optional[Dict[str, Any]] = None, extra_updates: Optional[Dict[str, Any]] = None) -> MemoryItem`

### `_stale_operation(operation: MemoryOperation) -> MemoryOperation`

### `_operation_digest_for_patch(patch: DurableMemoryPatch, operation: MemoryOperation, *, mutation_identity: Dict[str, Any]) -> str`

### `_barrier_outbox_events(*, operation: MemoryOperation, control_state: MemoryControlState, commit_id: str, sequence: int) -> List[MemoryOutboxEvent]`

### `_coerce_iso_timestamp(value: str, *, field: str) -> Optional[datetime]`

Parse a stored ISO timestamp string, tolerating a trailing 'Z'.

Returns None on a malformed value so the caller can drop just that one field instead of
letting a single drifted string abort the whole patch. Logs the field name only, never the
raw value, which can carry memory text.
