# `utils.memory.canonical_required_processing`

<small>`utils/memory/canonical_required_processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/canonical_required_processing.py)</small>

Required processing for explicit canonical memory submissions.

User/API/MCP/plugin ``create_memory`` calls remain immediately readable as
Short-term items. They are not promotion-eligible until this processor has
normalized the assertion and attached an auditable receipt.

**`_PREDICATE_RE`** = `re.compile('^[a-z][a-z0-9_]{1,63}$')`

**`MAX_REQUIRED_PROCESSING_ITEMS_PER_PASS`** = `25`

**`REQUIRED_PROCESSING_QUERY_SCAN_MULTIPLIER`** = `4`

**`MAX_REQUIRED_PROCESSING_QUERY_SCAN`** = `100`

**`MAX_REQUIRED_PROCESSING_FAILURE_ATTEMPTS`** = `3`

**`REQUIRED_PROCESSING_ATTEMPT_LEASE_SECONDS`** = `600`

**`REQUIRED_PROCESSING_RETRY_BASE_SECONDS`** = `300`

**`REQUIRED_PROCESSING_RETRY_MAX_SECONDS`** = `3600`

**`REQUIRED_PROCESSING_RETRY_STATE_SCHEMA_VERSION`** = `'canonical_required_processing_retry.v1'`

**`REQUIRED_PROCESSING_STATUS_BLOCKED`** = `'processing_blocked'`

**`REQUIRED_PROCESSING_SYSTEM_PROMPT`** = `'\nYou normalize an explicit, authoritative memory submission before Omi admits it\nto Long-term memory and the knowledg`


## class `ProcessedRequiredMemory(BaseModel)`

- **`content`** = `str`
- **`subject_entity_id`** = `str`
- **`predicate`** = `str`
- **`arguments`** = `Dict[str, Any]`
- **`sensitivity_labels`** = `List[str]`
- **`rationale`** = `str`

### `strip_text(cls, value: str) -> str`

`@field_validator('content', 'subject_entity_id', 'predicate', 'rationale')` `@classmethod`

### `validate_predicate(cls, value: str) -> str`

`@field_validator('predicate')` `@classmethod`

### `normalize_sensitivity(cls, value: List[str]) -> List[str]`

`@field_validator('sensitivity_labels')` `@classmethod`

## class `RequiredProcessingSubjectContradiction(ValueError)`

The normalization model attempted to replace a known source subject.

## class `RequiredProcessingRetryState(BaseModel)`

Revision-scoped operational state for one required normalization.

- **`schema_version`** = `str`
- **`uid`** = `str`
- **`memory_id`** = `str`
- **`source_item_revision`** = `int`
- **`source_content_hash`** = `Optional[str]`
- **`attempt_count`** = `int`
- **`status`** = `Literal['retryable', 'in_progress', 'quarantined', 'terminal_review']`
- **`last_error_code`** = `str`
- **`last_attempt_at`** = `datetime`
- **`next_attempt_at`** = `Optional[datetime]`
- **`lease_owner`** = `Optional[str]`
- **`lease_expires_at`** = `Optional[datetime]`

### `validate_state(self)`

`@model_validator(mode='after')`

## class `RequiredMemoryProcessingResult`

Decorators: `dataclass(frozen=True)`

- **`memory_id`** = `str`
- **`processed`** = `bool`
- **`attempted`** = `bool`
- **`retryable`** = `bool`
- **`quarantined`** = `bool`
- **`skipped_reason`** = `Optional[str]`
- **`error_code`** = `Optional[str]`

## class `RequiredProcessingClaim`

Named result for one revision-scoped processing lease decision.

Decorators: `dataclass(frozen=True)`

- **`state`** = `Optional[RequiredProcessingRetryState]`
- **`item`** = `Optional[MemoryItem]`
- **`claimed`** = `bool`
- **`reason`** = `str`

## class `RequiredMemoryProcessingReport`

Decorators: `dataclass`

- **`uid`** = `str`
- **`attempted_count`** = `int`
- **`processed_memory_ids`** = `List[str]`
- **`skipped_memory_ids`** = `List[str]`
- **`failed_memory_ids`** = `List[str]`
- **`retryable_memory_ids`** = `List[str]`
- **`quarantined_memory_ids`** = `List[str]`

## class `RequiredProcessingAttempt`

Decorators: `dataclass(frozen=True)`

- **`result`** = `RequiredMemoryProcessingResult | None`
- **`context`** = `tuple[MemoryItem, RequiredProcessingRetryState, str, datetime] | None`

## Functions

### `is_pending_required_processing(item: MemoryItem) -> bool`

### `list_pending_required_processing_items(uid: str, *, db_client: Any = None, limit: int = 25, captured_after: Optional[datetime] = None, captured_before: Optional[datetime] = None, cursor: Optional[Dict[str, Any]] = None) -> List[MemoryItem]`

### `list_receipted_required_processing_items(uid, *, db_client, limit = 100, cursor = None)`

Use the same required-intake index; ordinary observations never fill this page.

### `invoke_required_memory_processor(item: MemoryItem, llm: Any) -> ProcessedRequiredMemory`

### `process_required_memory_item(uid, memory_id, *, db_client = None, processor = None, now = None, attempt_lease_seconds = REQUIRED_PROCESSING_ATTEMPT_LEASE_SECONDS, result_guard = None, expected_head_commit_id = None)`

### `async process_required_memory_item_async(uid, memory_id, *, db_client, processor, timeout_seconds, result_guard = None, now = None)`

The same revision lease/receipt path without holding a DB worker on IO.

Cancellation cannot stop executor IO. A cancelled call never settles or
releases its lease; the next sweep reclaims it after the ordinary TTL.

### `async run_required_memory_processing_async(uid, *, db_client, processor, now = None, limit = 25, attempt_lease_seconds = REQUIRED_PROCESSING_ATTEMPT_LEASE_SECONDS, result_guard = None, job_budget_guard = None)`

Claim on the DB pool, normalize on the model pool, then fence and settle.

No worker holds a database thread across a provider wait. Retry/quarantine,
source and generation fences are identical to explicit synchronous intake.

### `commit_required_processing(item: MemoryItem, processed: ProcessedRequiredMemory, *, db_client: Any, now: datetime, attempt_count: int = 1) -> MemoryItem`

Persist L2 normalization without a second LLM call.

Consolidation uses this so an explicit submission is receipted and routed
from one planner decision. Conversation Short-term rows are already
processed and never enter this path.

### `run_required_memory_processing(uid: str, *, db_client: Any = None, processor: Optional[RequiredMemoryProcessor] = None, now: Optional[datetime] = None, limit: int = 25, attempt_lease_seconds: int = REQUIRED_PROCESSING_ATTEMPT_LEASE_SECONDS, result_guard: Optional[Callable[[], None]] = None) -> RequiredMemoryProcessingReport`

## Internal functions

### `_snapshot_payload(snapshot: Any) -> Dict[str, Any]`

### `_read_control_state(uid: str, *, db_client: Any) -> MemoryControlState`

### `_coerce_utc(value: datetime) -> datetime`

### `_retry_state_document_path(uid: str, item: MemoryItem) -> str`

### `_retry_delay(attempt_count: int) -> timedelta`

### `_claim_retry_state_transaction(transaction: Any, db_client: Any, uid: str, expected_item: MemoryItem, lease_owner: str, now: datetime, lease_seconds: int) -> RequiredProcessingClaim`

`@transactional`

### `_claim_retry_state(uid: str, item: MemoryItem, *, lease_owner: str, now: datetime, db_client: Any, lease_seconds: int = REQUIRED_PROCESSING_ATTEMPT_LEASE_SECONDS) -> RequiredProcessingClaim`

### `_release_deferred_retry_state_transaction(transaction: Any, db_client: Any, uid: str, item: MemoryItem, *, lease_owner: str, now: datetime) -> None`

`@transactional`

Release a Flex-capacity deferral without spending the quality retry budget.

### `_release_deferred_retry_state(uid: str, item: MemoryItem, *, lease_owner: str, now: datetime, db_client: Any) -> None`

### `_transition_retry_state_transaction(transaction: Any, db_client: Any, uid: str, item: MemoryItem, *, lease_owner: str, error_code: str, now: datetime, terminal: bool) -> RequiredProcessingRetryState`

`@transactional`

### `_transition_retry_state(uid: str, item: MemoryItem, *, lease_owner: str, error_code: str, now: datetime, terminal: bool, db_client: Any) -> RequiredProcessingRetryState`

### `_delete_retry_state_transaction(transaction: Any, db_client: Any, uid: str, item: MemoryItem, lease_owner: str) -> None`

`@transactional`

### `_delete_retry_state(uid: str, item: MemoryItem, *, lease_owner: str, db_client: Any) -> None`

### `_response_content(response: Any) -> str`

### `_processing_receipt(item: MemoryItem, processed: ProcessedRequiredMemory, *, now: datetime) -> Dict[str, Any]`

### `_read_current_item(item: MemoryItem, *, db_client: Any) -> Optional[MemoryItem]`

### `_completed_or_replaced_result(item: MemoryItem, *, db_client: Any) -> Optional[RequiredMemoryProcessingResult]`

### `_subject_kind_from_id(subject_entity_id: str) -> str`

### `_conserved_processed_source_attribution(item: MemoryItem, processed: ProcessedRequiredMemory) -> Dict[str, Any]`

Keep an explicit captured subject authoritative across LLM normalization.

### `_apply_processed_result(item: MemoryItem, processed: ProcessedRequiredMemory, *, attempt_count: int, db_client: Any, now: datetime, expected_head_commit_id: Optional[str] = None) -> ApplyStatus`

### `_apply_terminal_quarantine(item: MemoryItem, *, attempt_count: int, error_code: str, db_client: Any, now: datetime) -> ApplyStatus`

Commit a terminal blocked disposition through the canonical ledger.

### `_attempted_result(result: RequiredMemoryProcessingResult) -> RequiredMemoryProcessingResult`

### `_record_processing_failure(uid: str, item: MemoryItem, state: RequiredProcessingRetryState, *, lease_owner: str, error_code: str, now: datetime, db_client: Any) -> RequiredMemoryProcessingResult`

### `_quarantine_exhausted_state(uid: str, item: MemoryItem, state: RequiredProcessingRetryState, *, now: datetime, db_client: Any) -> RequiredMemoryProcessingResult`

### `_require_processing_writer(control, item)`

### `_begin_required_processing(uid: str, memory_id: str, *, db_client: Any = None, now: Optional[datetime] = None, attempt_lease_seconds: int = REQUIRED_PROCESSING_ATTEMPT_LEASE_SECONDS) -> RequiredProcessingAttempt`

### `_settle_required_processing(uid, context, *, db_client, processed = None, error = None, result_guard = None, expected_head_commit_id = None)`
