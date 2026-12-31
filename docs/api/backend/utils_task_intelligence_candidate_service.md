# `utils.task_intelligence.candidate_service`

<small>`utils/task_intelligence/candidate_service.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/candidate_service.py)</small>

Candidate lifecycle orchestration and post-commit integration policy.

**`_PROVIDER_ATTEMPT_OUTCOMES`** = `frozenset({'not_sent', 'definite_error', 'in_doubt', 'accepted'})`


## class `WorkstreamCandidateResolver(Protocol)`

### `__call__(self, uid: str, candidate: CandidateRecord, account_generation: int) -> CandidateResolutionReceipt`

## Functions

### `provider_dispatch_blocked_by_account_deletion(uid: str) -> bool`

Use the shared fail-closed fence before any per-user provider call.

### `register_workstream_candidate_resolver(resolver: WorkstreamCandidateResolver) -> None`

### `clear_workstream_candidate_resolver() -> None`

### `create_candidate(uid: str, proposal: CandidateCreate, *, idempotency_key: str, account_generation: int) -> CandidateRecord`

### `dispatch_task_integration_blocking(uid: str, candidate_id: str, task_id: str, *, account_generation: int, firestore_client: Any = None) -> bool`

Claim, confirm the lease, sync, and complete before returning.

True when this call recorded the attempt (success, terminal noop, or retryable failure).
False when the row was not claimed, deletion blocks access, or the lease was lost
before the provider call. A provider exception is recorded as a failure and re-raised.

### `drain_candidate_integrations(uid: str, *, account_generation: int, limit: int = 100) -> int`

### `accept_candidate(uid: str, candidate_id: str, *, account_generation: int, summary_item: Optional[SummaryTaskReference] = None, review_edits: Optional[dict] = None) -> CandidateResolutionReceipt`

### `reject_candidate(uid: str, candidate_id: str, *, reason: Optional[str], account_generation: int) -> CandidateResolutionReceipt`

### `expire_candidate(uid: str, candidate_id: str, *, reason: Optional[str], account_generation: int) -> CandidateResolutionReceipt`

## Internal functions

### `_classified_provider_outcome(outcome: str, *, succeeded: bool) -> str`

### `_recorded_external_task_id(result: dict) -> Optional[str]`

### `_fail_missing_task(uid: str, candidate_id: str, *, account_generation: int, lease_token: str, firestore_client: Any = None) -> None`

### `_record_integration_result(uid: str, candidate_id: str, task: dict, *, account_generation: int, lease_token: str, firestore_client: Any = None) -> bool`

Run the provider sync and complete or fail the lease. Blocking.

The lease is confirmed first (outcome still ``not_sent``). ``on_provider_attempt``
marks it ``in_doubt`` at the provider boundary, so a crash or timeout after the
request may be sent is never retried, while a crash before it stays retryable.
A definite pre-accept failure overwrites the marker when the call returns.

### `_claim_task_integration(uid: str, candidate_id: str, task_id: str, *, account_generation: int, firestore_client: Any = None)`

Claim the outbox row and load the task. ``(None, None)`` when the claim is lost.

The claim transaction is the only gate that may schedule a provider call.
``in_doubt`` and a recorded external id are resolved there, on ``firestore_client``.

### `_retain_lease_for_provider_call(uid: str, candidate_id: str, lease_token: str, *, firestore_client: Any = None) -> bool`

Fresh lease iff this token still owns the processing row. Otherwise do not export.

### `_dispatch_task_integration(uid: str, candidate_id: str, task_id: str, *, account_generation: int) -> bool`

Accept path: claim, then schedule the provider sync. Returns before it finishes.

### `_sync_task_reminder(uid: str, task_id: str) -> None`

Reconcile the client-scheduled reminder for a task an accepted Candidate wrote (#5085).

Accepting a suggestion creates tasks with a due date and can reschedule or complete an
existing one, so it owes the same reconciliation as the action-item routes.
