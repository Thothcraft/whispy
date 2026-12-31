# `models.memory_operations`

<small>`models/memory_operations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_operations.py)</small>

**`_TERMINAL_STATUSES`** = `{MemoryOperationStatus.committed, MemoryOperationStatus.skipped_idempotent, MemoryOperationStatus.permanent_failure, Mem`


## class `MemoryOperationType(str, Enum)`

- **`source_candidate`** = `'source_candidate'`
- **`source_replacement`** = `'source_replacement'`
- **`synthesis`** = `'synthesis'`
- **`long_term_apply`** = `'long_term_apply'`
- **`user_mutation`** = `'user_mutation'`
- **`archive_transition`** = `'archive_transition'`
- **`projection_sync`** = `'projection_sync'`
- **`vector_sync`** = `'vector_sync'`
- **`graph_enrichment`** = `'graph_enrichment'`
- **`deletion`** = `'deletion'`
- **`ledger_mutation`** = `'ledger_mutation'`

## class `MemoryOperationStatus(str, Enum)`

- **`pending`** = `'pending'`
- **`committed`** = `'committed'`
- **`skipped_idempotent`** = `'skipped_idempotent'`
- **`retryable_failure`** = `'retryable_failure'`
- **`permanent_failure`** = `'permanent_failure'`
- **`stale_generation`** = `'stale_generation'`

## class `MemoryLedgerReopenReceipt(BaseModel)`

Atomic source-to-tail receipt for standalone ledger reopening.

This is journal metadata, not a second memory authority.  One receipt is
keyed by the closed source memory id so concurrent requests with different
client operation UUIDs cannot create multiple current tails.

- **`schema_version`** = `str`
- **`uid`** = `str`
- **`source_memory_id`** = `str`
- **`replacement_memory_id`** = `str`
- **`operation_id`** = `str`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
- **`source_item_revision`** = `int`
- **`source_content_hash`** = `str`
- **`committed_at`** = `datetime`

### `validate_required_nonblank(cls, value: str) -> str`

`@field_validator('uid', 'source_memory_id', 'replacement_memory_id', 'operation_id', 'source_content_hash')` `@classmethod`

### `validate_nonnegative(cls, value: int) -> int`

`@field_validator('account_generation', 'source_generation', 'source_item_revision')` `@classmethod`

## class `OperationLogicalPayload(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`decision`** = `str`
- **`memory_text`** = `Optional[str]`
- **`target_memory_id`** = `Optional[str]`
- **`result_status`** = `Optional[str]`
- **`supersedes`** = `List[str]`
- **`subject_entity_id`** = `Optional[str]`
- **`predicate`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`target_tier`** = `Optional[str]`
- **`target_visibility`** = `Optional[str]`
- **`target_user_asserted`** = `Optional[bool]`
- **`clear_graph_assertion`** = `Optional[bool]`
- **`mutation_metadata`** = `Optional[Dict[str, Any]]`
- **`metadata`** = `Dict[str, Any]`

### `canonical(self) -> Dict[str, Any]`

## class `MemoryOperation(BaseModel)`

- **`operation_id`** = `str`
- **`uid`** = `str`
- **`operation_type`** = `MemoryOperationType`
- **`status`** = `MemoryOperationStatus`
- **`source_packet_id`** = `Optional[str]`
- **`target_memory_id`** = `Optional[str]`
- **`evidence_ids`** = `List[str]`
- **`logical_payload`** = `OperationLogicalPayload`
- **`logical_payload_digest`** = `str`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
- **`observed_head_commit_id`** = `Optional[str]`
- **`committed_head_commit_id`** = `Optional[str]`
- **`committed_sequence`** = `Optional[int]`
- **`committed_memory_item_ids`** = `List[str]`
- **`committed_outbox_event_ids`** = `List[str]`
- **`attempt_count`** = `int`
- **`error_code`** = `Optional[str]`
- **`untrusted_proposed_operation_id`** = `Optional[str]`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`

### `new(cls, *, uid: str, operation_type: MemoryOperationType, source_packet_id: Optional[str], target_memory_id: Optional[str], evidence_ids: List[str], logical_payload: OperationLogicalPayload | Dict[str, Any], account_generation: int, source_generation: int, observed_head_commit_id: Optional[str] = None, proposed_operation_id: Optional[str] = None) -> 'MemoryOperation'`

`@classmethod`

### `validate_required_nonblank(cls, value: str) -> str`

`@field_validator('operation_id', 'uid')` `@classmethod`

### `validate_optional_nonblank(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('committed_head_commit_id', 'error_code')` `@classmethod`

### `validate_nonnegative(cls, value: int) -> int`

`@field_validator('account_generation', 'source_generation', 'attempt_count')` `@classmethod`

### `validate_optional_nonnegative(cls, value: Optional[int]) -> Optional[int]`

`@field_validator('committed_sequence')` `@classmethod`

### `validate_timezone(cls, value: datetime) -> datetime`

`@field_validator('created_at', 'updated_at')` `@classmethod`

### `validate_integrity(self)`

`@model_validator(mode='after')`

### `mark_retryable(self, error_code: str) -> 'MemoryOperation'`

### `mark_committed(self, committed_head_commit_id: str, *, committed_sequence: int, committed_memory_item_ids: Optional[List[str]] = None, committed_outbox_event_ids: Optional[List[str]] = None) -> 'MemoryOperation'`

### `is_stale(self, *, account_generation: int, source_generation: int) -> bool`

**Internal methods**

### `_transition(self, *, status: MemoryOperationStatus, **updates: Any) -> 'MemoryOperation'`

## Functions

### `build_operation_id(*, uid: str, operation_type: MemoryOperationType | str, source_packet_id: Optional[str], target_memory_id: Optional[str], evidence_ids: List[str], logical_payload: OperationLogicalPayload | Dict[str, Any], account_generation: int, source_generation: int, observed_head_commit_id: Optional[str] = None, output_index: Optional[int] = None) -> str`

Build a server-owned logical idempotency ID.

`observed_head_commit_id` and model output order/index are intentionally ignored.
Account/source generations are included so deletes/purges reset identity space.

### `logical_payload_digest(value: OperationLogicalPayload | Dict[str, Any]) -> str`

## Internal functions

### `_coerce_logical_payload(value: OperationLogicalPayload | Dict[str, Any]) -> OperationLogicalPayload`
