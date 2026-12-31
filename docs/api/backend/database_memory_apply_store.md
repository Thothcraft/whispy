# `database.memory_apply_store`

<small>`database/memory_apply_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_apply_store.py)</small>

Canonical Firestore apply adapter for long-term memory patches (WS-G7).

**`_DIRECT_USER_LEDGER_EVIDENCE_TYPES`** = `{'explicit_user_correction', 'explicit_user_reopen', 'explicit_user_revert'}`

**`_DIRECT_USER_WRITE_AUTHORITY`** = `object()`

**`_DIRECT_USER_MUTATION_PATCH_FIELDS`** = `frozenset({'patch_id', 'packet_id', 'run_id', 'observed_head_commit_id', 'idempotency_key', 'decision', 'target_memory_i`

**`_LEDGER_MIGRATION_PATCH_FIELDS`** = `frozenset({'patch_id', 'packet_id', 'run_id', 'observed_head_commit_id', 'idempotency_key', 'decision', 'target_memory_i`

**`F`** = `TypeVar('F', bound=Callable[..., Any])`

**`M`** = `TypeVar('M', bound=BaseModel)`

**`_MAX_FIRESTORE_TRANSACTION_MUTATIONS`** = `500`


## class `MemoryFirestoreApplyError(Exception)`

## class `EvidenceIdentityConflict(MemoryFirestoreApplyError)`

A proposed evidence record reuses an active evidence_id for a different source.

## class `CanonicalMemoryIntakePausedError(MemoryFirestoreApplyError)`

The deployment-wide incident fence has paused canonical mutations.

## class `MissingMemoryDocument(MemoryFirestoreApplyError)`

## class `ConversationSourceReplacementConflict(MemoryFirestoreApplyError)`

The source snapshot changed after replacement planning.

## class `ConversationSourceReplacementLimitError(MemoryFirestoreApplyError)`

A source replacement cannot fit in one Firestore transaction.

## class `CanonicalMemoryTombstoneConflict(MemoryFirestoreApplyError)`

The canonical item/control snapshot changed during a privacy tombstone.

## class `CanonicalMemoryTombstoneLimitError(MemoryFirestoreApplyError)`

A privacy tombstone cannot fit in one Firestore transaction.

## class `CanonicalReviewResolutionConflict(MemoryFirestoreApplyError)`

A canonical review was already resolved or no longer owns its source revision.

### `__init__(self, status: str, message: str, *, review_item: Optional[Dict[str, Any]] = None)`

## class `CanonicalApplyWrite`

One server-built canonical apply staged inside a source replacement.

Decorators: `dataclass(frozen=True)`

- **`operation`** = `MemoryOperation`
- **`patch_payload`** = `Dict[str, Any]`
- **`evidence`** = `List[MemoryEvidence]`

## class `ConversationSourceReplacementResult`

Decorators: `dataclass(frozen=True)`

- **`control_state`** = `MemoryControlState`
- **`retracted_memory_ids`** = `List[str]`
- **`committed_memory_ids`** = `List[str]`
- **`reactivated_memory_ids`** = `List[str]`
- **`tombstoned_evidence_ids`** = `List[str]`

## class `CanonicalMemoryTombstoneResult`

Decorators: `dataclass(frozen=True)`

- **`control_state`** = `MemoryControlState`
- **`memory_items`** = `List[MemoryItem]`
- **`tombstoned_evidence_ids`** = `List[str]`

## class `CanonicalReviewResolution`

Decorators: `dataclass(frozen=True)`

- **`review_id`** = `str`
- **`memory_id`** = `str`
- **`decision`** = `str`
- **`reason`** = `str`
- **`authority`** = `Optional[str]`
- **`expected_candidate`** = `Optional[Dict[str, Any]]`
- **`mutation_target_memory_id`** = `Optional[str]`
- **`correction_record`** = `Optional[Dict[str, Any]]`

## class `_MemoryControlFence` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`head_commit_id`** = `str`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
- **`commit_sequence`** = `int`

## class `MemoryApplyDoc(TypedDict)`

Firestore document contract for the memory-apply store.

Captures the union of keys read into ``MemoryControlState``,
``MemoryOperation``, ``MemoryEvidence`` and ``MemoryItem`` plus the
``commit`` and ``state-head`` projections written back through this store.
Every key is optional because each read uses ``**`` into a pydantic model
that supplies defaults, and the document shape varies per collection.

- **`uid`** = `str`
- **`head_commit_id`** = `str`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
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
- **`operation_id`** = `str`
- **`operation_type`** = `Any`
- **`status`** = `Any`
- **`source_packet_id`** = `Optional[str]`
- **`target_memory_id`** = `Optional[str]`
- **`evidence_ids`** = `List[str]`
- **`logical_payload`** = `Any`
- **`logical_payload_digest`** = `str`
- **`observed_head_commit_id`** = `Optional[str]`
- **`committed_head_commit_id`** = `Optional[str]`
- **`committed_sequence`** = `Optional[int]`
- **`committed_memory_item_ids`** = `List[str]`
- **`committed_outbox_event_ids`** = `List[str]`
- **`attempt_count`** = `int`
- **`error_code`** = `Optional[str]`
- **`untrusted_proposed_operation_id`** = `Optional[str]`
- **`created_at`** = `datetime`
- **`evidence_id`** = `str`
- **`source_type`** = `str`
- **`source_id`** = `Optional[str]`
- **`source_version`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`
- **`artifact_refs`** = `List[Dict[str, Any]]`
- **`artifact_preservation`** = `Any`
- **`quote_refs`** = `List[Dict[str, Any]]`
- **`content_hash`** = `Optional[str]`
- **`lineage_id`** = `Optional[str]`
- **`source_state`** = `Any`
- **`source_state_reason`** = `Any`
- **`provenance_visibility`** = `Any`
- **`redaction_status`** = `Any`
- **`encryption_or_redaction_status`** = `Any`
- **`patch_id`** = `Optional[str]`
- **`commit_id`** = `Optional[str]`
- **`client_device_id`** = `Optional[str]`
- **`memory_id`** = `str`
- **`canonical_memory_id`** = `Optional[str]`
- **`version`** = `int`
- **`tier`** = `Any`
- **`processing_state`** = `Any`
- **`content`** = `Optional[str]`
- **`evidence`** = `List[Dict[str, Any]]`
- **`source_ids`** = `List[str]`
- **`sensitivity_labels`** = `List[str]`
- **`visibility`** = `str`
- **`user_asserted`** = `bool`
- **`captured_at`** = `datetime`
- **`expires_at`** = `Optional[datetime]`
- **`ledger_commit_id`** = `Optional[str]`
- **`ledger_sequence`** = `Optional[int]`
- **`item_revision`** = `int`
- **`source_commit_id`** = `Optional[str]`
- **`source_commit_sequence`** = `Optional[int]`
- **`promotion`** = `Optional[Dict[str, Any]]`
- **`capture_device_ids`** = `List[str]`
- **`primary_capture_device`** = `Optional[str]`
- **`corroboration_count`** = `int`
- **`last_corroborated_at`** = `Optional[datetime]`
- **`confidence`** = `Optional[float]`
- **`superseded_by`** = `Optional[str]`
- **`subject_entity_id`** = `Optional[str]`
- **`predicate`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`kg_extracted`** = `bool`
- **`graph_ready`** = `bool`
- **`graph_assertion_id`** = `Optional[str]`
- **`graph_plan_hash`** = `Optional[str]`
- **`memory_item_ids`** = `List[str]`
- **`outbox_event_ids`** = `List[str]`
- **`schema_version`** = `int`
- **`source`** = `str`

## Functions

### `require_canonical_intake_enabled() -> None`

Fence every canonical intake boundary with the global deployment mode.

### `transactional(func: F) -> F`

Typed facade over ``google.cloud.firestore_v1.transactional``.

Delegates to the real Firestore decorator when the SDK is importable;
otherwise falls back to a transaction-lifecycle simulator used by local
unit tests that mock Firestore.

### `apply_long_term_patch_firestore(*, uid: str, operation_id: str, patch_payload: Dict[str, Any], proposed_operation: Optional[MemoryOperation] = None, proposed_evidence: Optional[List[MemoryEvidence]] = None, review_resolution: Optional[CanonicalReviewResolution] = None, required_source_item: Optional[MemoryItem] = None, ledger_reopen_receipt: Optional[MemoryLedgerReopenReceipt] = None, allow_ledger_migration: bool = False, _direct_user_authority: object | None = None, db_client: Any = db) -> ApplyResult`

Apply a memory Long-term patch through the Firestore transaction boundary.

The pure contract in `models.memory_apply` stays dependency-free. This
adapter owns authoritative Firestore reads/writes and never trusts caller
snapshots for control state, operation state, or evidence/source state.

### `apply_direct_user_long_term_patch_firestore(*, uid: str, operation_id: str, patch_payload: Dict[str, Any], proposed_operation: Optional[MemoryOperation] = None, proposed_evidence: Optional[List[MemoryEvidence]] = None, review_resolution: Optional[CanonicalReviewResolution] = None, required_source_item: Optional[MemoryItem] = None, ledger_reopen_receipt: Optional[MemoryLedgerReopenReceipt] = None, allow_ledger_migration: bool = False, db_client: Any = db) -> ApplyResult`

Apply a mutation admitted only through the trusted user-facing adapter.

User authority is an opaque in-process capability. It is deliberately not
inferred from operation ids, packet prefixes, evidence, or patch content.

### `replace_conversation_source_firestore(*, uid: str, conversation_id: str, replacement_id: str, replacement_digest: str, replacement_operation: MemoryOperation, observed_control: MemoryControlState, expected_source_items: List[MemoryItem], expected_reactivation_items: List[MemoryItem], writes: List[CanonicalApplyWrite], deletion_gate_token: str | None = None, require_deletion_gate: bool = True, db_client: Any = db) -> ConversationSourceReplacementResult`

Atomically replace every active item sourced from one conversation.

Planning and the source scan happen outside the transaction. The observed
control fence is revalidated inside the transaction before every source
item/evidence and every proposed operation target is read. Any intervening
canonical write therefore restarts planning instead of committing a partial
or stale replacement.

### `tombstone_memory_items_firestore(*, uid: str, reason: str, observed_control: MemoryControlState, expected_items: List[MemoryItem], preserved_evidence_ids: Iterable[str], deletion_gate_token: str, review_resolution: Optional[CanonicalReviewResolution] = None, db_client: Any = db) -> CanonicalMemoryTombstoneResult`

Atomically journal and tombstone one bounded authoritative item set.

### `privacy_deletion_receipt_id(uid: str, memory_id: str) -> str`

Return a server-keyed, non-enumerable anti-resurrection identity.

### `atomic_bump_source_generation(uid: str, *, db_client: Any) -> MemoryControlState`

Atomically advance canonical apply ``source_generation`` (Q7 reprocess).

### `write_apply_result(*, transaction: Any, db_client: Any, collections: MemoryCollections, operation_ref: Any, result: ApplyResult) -> None`

### `read_model(*, ref: Any, transaction: Any, model: type[M], label: str) -> M`

### `firestore_data(value: object) -> Any`

### `cleanup_expired_memory_deletion_receipts(uid: str, *, db_client: Any = db, now: datetime | None = None, limit: int = 128) -> int`

Remove only expired, content-free anti-resurrection receipts.

V2 receipts contain only a server-keyed identity and privacy epoch. Legacy
V1 receipts remain readable until their own expiry so rollout never drops
an existing deletion fence. Any malformed row fails closed.

## Internal functions

### `_direct_user_review_value(source_packet_id: str) -> Optional[bool]`

Return the review value for the trusted adapter's exact source shape.

### `_validate_direct_user_review_patch(*, uid: str, operation: MemoryOperation, patch_payload: Dict[str, Any], existing_item: MemoryItem, direct_user_authorized: bool) -> None`

Keep direct user-review operations scoped to review state.

The source packet is only a shape check. It never grants authority by
itself; callers must also arrive through the direct-user adapter.

### `_typed_doc(doc: Any) -> Dict[str, Any]`

Typed adapter for Firestore ``DocumentSnapshot.to_dict()`` reads.

### `_control_fence(control: MemoryControlState) -> _MemoryControlFence`

### `_privacy_delete_events(*, uid: str, item: MemoryItem, parent_control: MemoryControlState, committed_control: MemoryControlState, operation_id: str, reason: str, now: datetime) -> List[MemoryOutboxEvent]`

### `_read_canonical_review_resolution(*, transaction: Any, db_client: Any, collections: MemoryCollections, request: Optional[CanonicalReviewResolution]) -> Optional[Dict[str, Any]]`

### `_validate_canonical_review_source(*, review_item: Optional[Dict[str, Any]], request: Optional[CanonicalReviewResolution], item: MemoryItem) -> None`

### `_write_canonical_review_resolution(*, transaction: Any, db_client: Any, collections: MemoryCollections, request: Optional[CanonicalReviewResolution], review_item: Optional[Dict[str, Any]], commit_id: str, now: datetime) -> None`

### `_privacy_tombstoned_evidence(evidence: MemoryEvidence, *, scrub_source_identity: bool = False) -> MemoryEvidence`

Retain only non-content lineage identity after a user privacy deletion.

### `_privacy_tombstoned_memory_item(item: MemoryItem, *, embedded_evidence: List[MemoryEvidence], now: datetime, commit_id: str, commit_sequence: int, account_generation: int) -> MemoryItem`

Build the one content-free canonical tombstone shape.

Explicit memory deletion and empty conversation-source retraction must not
drift: both can carry knowledge-ledger bodies and trigger action prompts in
fields outside ``content``.  Keeping this scrubber shared makes every
privacy tombstone clear the complete semantic payload.

### `_tombstone_memory_items_firestore_transaction(transaction: Any, db_client: Any, uid: str, reason: str, observed_control: MemoryControlState, expected_items: List[MemoryItem], preserved_evidence_ids: frozenset[str], deletion_gate_token: str, review_resolution: Optional[CanonicalReviewResolution]) -> CanonicalMemoryTombstoneResult`

`@transactional`

### `_item_has_conversation_source(item: MemoryItem, conversation_id: str) -> bool`

### `_replacement_delete_events(*, uid: str, item: MemoryItem, parent_control: MemoryControlState, replacement_control: MemoryControlState, operation_id: str, now: datetime) -> List[MemoryOutboxEvent]`

### `_replacement_reactivation_events(*, uid: str, item: MemoryItem, parent_control: MemoryControlState, replacement_control: MemoryControlState, operation_id: str, now: datetime) -> List[MemoryOutboxEvent]`

### `_reactivate_replacement_lineage_item(*, item: MemoryItem, item_snapshot: Any, replacement_control: MemoryControlState, now: datetime) -> tuple[MemoryItem, MemoryGraphAssertion]`

### `_replacement_barrier_events(*, uid: str, parent_control: MemoryControlState, replacement_control: MemoryControlState, operation_id: str, now: datetime) -> List[MemoryOutboxEvent]`

### `_refresh_replacement_result(result: ApplyResult, *, prior_item: Optional[MemoryItem], prior_was_active_source: bool) -> ApplyResult`

### `_replacement_mutation_count(*, tombstoned_evidence_count: int, old_item_count: int, overlapping_item_count: int, new_evidence_count: int, results: List[ApplyResult]) -> int`

### `_empty_replacement_commit_id(*, uid: str, conversation_id: str, bumped_control: MemoryControlState, replacement_operation: MemoryOperation, deletion_gate_token: str | None, require_deletion_gate: bool) -> str`

Commit id for an empty source replacement (pure retraction).

Account-scale privacy deletion keys the epoch on the exclusive gate token.
Sync-bridge donor retraction is admitted without that lock
(``require_deletion_gate=False``); fence on the replacement operation
instead. A bare ``assert deletion_gate_token is not None`` here made every
donor that still had canonical rows fail with an empty AssertionError and
retry forever.

### `_replace_conversation_source_firestore_transaction(transaction: Any, db_client: Any, uid: str, conversation_id: str, replacement_id: str, replacement_digest: str, replacement_operation: MemoryOperation, observed_control: MemoryControlState, expected_source_items: List[MemoryItem], expected_reactivation_items: List[MemoryItem], writes: List[CanonicalApplyWrite], deletion_gate_token: str | None, require_deletion_gate: bool) -> ConversationSourceReplacementResult`

`@transactional`

### `_atomic_bump_source_generation_transaction(transaction: Any, db_client: Any, uid: str) -> MemoryControlState`

`@transactional`

### `_apply_long_term_patch_firestore_transaction(transaction: Any, db_client: Any, uid: str, operation_id: str, patch_payload: Dict[str, Any], proposed_operation: Optional[MemoryOperation], proposed_evidence: Optional[List[MemoryEvidence]], review_resolution: Optional[CanonicalReviewResolution], required_source_item: Optional[MemoryItem], ledger_reopen_receipt: Optional[MemoryLedgerReopenReceipt], allow_ledger_migration: bool = False, direct_user_authorized: bool = False) -> ApplyResult`

`@transactional`

### `_evidence_identity_payload(evidence: MemoryEvidence) -> Dict[str, Any]`

### `_read_or_stage_authoritative_evidence(*, db_client: Any, transaction: Any, collections: MemoryCollections, evidence_ids: Iterable[str], proposed_evidence: Optional[List[MemoryEvidence]]) -> tuple[List[MemoryEvidence], List[tuple[Any, MemoryEvidence]]]`

### `_read_authoritative_target_item(*, db_client: Any, transaction: Any, collections: MemoryCollections, operation: MemoryOperation) -> Optional[MemoryItem]`

### `_read_authoritative_superseded_items(*, db_client: Any, transaction: Any, collections: MemoryCollections, operation: MemoryOperation) -> List[MemoryItem]`

### `_validate_authoritative_targets(*, db_client: Any, transaction: Any, collections: MemoryCollections, operation: MemoryOperation, control_state: MemoryControlState) -> Optional[ApplyResult]`

### `_validate_required_ledger_source(*, db_client: Any, transaction: Any, collections: MemoryCollections, expected: Optional[MemoryItem], operation: MemoryOperation, control_state: MemoryControlState, ledger_reopen_receipt: Optional[MemoryLedgerReopenReceipt] = None) -> Optional[ApplyResult]`

Fence a user-selected ledger source in the same transaction as its append.

### `_operation_target_ids(operation: MemoryOperation) -> List[str]`

### `_target_not_active(control_state: MemoryControlState, operation: MemoryOperation, reason: str) -> ApplyResult`

### `_source_not_active(control_state: MemoryControlState, operation: MemoryOperation, reason: str) -> ApplyResult`

### `_memory_state_head_from_control(control_state: MemoryControlState) -> MemoryApplyDoc`
