# `utils.task_intelligence.workstream_association`

<small>`utils/task_intelligence/workstream_association.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/workstream_association.py)</small>

Evidence association into durable workflow workstreams.

**`ASSOCIATION_POLICY_VERSION`** = `'association.v1'`

**`ASSOCIATION_INDEX_VERSION`** = `'workstream-association-v2'`

**`ASSOCIATION_TOP_K`** = `5`

**`RECURRENCE_POLICY_VERSION`** = `'recurrence.v1'`

**`RECURRENCE_MIN_OCCURRENCES`** = `2`

**`RECURRENCE_MIN_DISTINCT_DAYS`** = `2`

**`RECURRENCE_MIN_CONFIDENCE`** = `0.7`

**`ASSOCIATION_PROMPT_V1`** = `'You associate one minimized canonical-memory evidence summary with an existing workstream.\n\nWorkstreams cluster by in`


## class `AssociationAdjudicator(Protocol)`

### `__call__(self, request: AssociationAdjudicationInput) -> AssociationJudgment`

## Functions

### `associate_workflow_evidence(uid: str, evidence: AssociationEvidence, *, account_generation: Optional[int] = None, firestore_client: Any = None, retrieve_ids: Callable[..., list[str]] = query_workstream_association_candidates, hydrate: Callable[..., Optional[Workstream]] = workstreams_db.get_workstream, purge_stale: Callable[..., bool] = delete_workstream_association_vector, adjudicate: AssociationAdjudicator = _default_adjudicator, append_event: Callable[..., Any] = workstreams_db.append_workstream_event, telemetry: Optional[AssociationTelemetry] = None) -> AssociationOutcome`

Retrieve, hydrate, adjudicate, and append one minimized material event.

### `consume_recurrence_signal(uid: str, signal: CanonicalRecurrenceSignal, *, account_generation: int = 0, firestore_client: Any = None, create_candidate: Callable[..., Any] = candidate_service.create_candidate) -> RecurrenceConsumptionOutcome`

### `persist_recurrence_signals_for_maintenance(uid: str, signals: Iterable[CanonicalRecurrenceSignal], *, firestore_client: Any = None, enqueue: Callable[..., RecurrenceInboxReceipt] = recurrence_inbox_db.enqueue_recurrence_signal) -> int`

Durably hand off a consolidation batch before its memory watermark advances.

### `drain_recurrence_inbox_for_maintenance(uid: str, signals: Iterable[CanonicalRecurrenceSignal] = (), *, firestore_client: Any = None, list_pending: Callable[..., list[RecurrenceInboxReceipt]] = recurrence_inbox_db.list_pending_recurrence_receipts, complete: Callable[..., None] = recurrence_inbox_db.complete_recurrence_receipt, retry: Callable[..., None] = recurrence_inbox_db.retry_recurrence_receipt) -> int`

### `consume_recurrence_signals_for_maintenance(uid: str, signals: Iterable[CanonicalRecurrenceSignal], *, firestore_client: Any = None, enqueue: Callable[..., RecurrenceInboxReceipt] = recurrence_inbox_db.enqueue_recurrence_signal, list_pending: Callable[..., list[RecurrenceInboxReceipt]] = recurrence_inbox_db.list_pending_recurrence_receipts, complete: Callable[..., None] = recurrence_inbox_db.complete_recurrence_receipt, retry: Callable[..., None] = recurrence_inbox_db.retry_recurrence_receipt) -> int`

### `associate_canonical_evidence(*args: Any, **kwargs: Any) -> AssociationOutcome`

Deprecated compatibility alias for :func:`associate_workflow_evidence`.

The old symbol remains import-compatible for released/non-owned callers;
all new task code should use the neutral workflow entrypoint.

## Internal functions

### `_default_adjudicator(request: AssociationAdjudicationInput) -> AssociationJudgment`

### `_association_idempotency_key(evidence: AssociationEvidence, workstream_id: str) -> str`

### `_recurrence_idempotency_key(signal: CanonicalRecurrenceSignal) -> str`
