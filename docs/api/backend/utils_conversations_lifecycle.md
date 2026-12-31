# `utils.conversations.lifecycle`

<small>`utils/conversations/lifecycle.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/lifecycle.py)</small>

The exclusive owner of conversation lifecycle mutations.

Drivers submit typed intents here; this module owns lifecycle state changes and
the durable finalization handoff. Database helpers remain storage primitives,
including the atomic outbox transaction, but no router or processor may mutate
lifecycle fields directly.

**`_STATUS_TRANSITIONS`** = `{ConversationStatus.in_progress.value: {ConversationStatus.processing.value, ConversationStatus.merging.value, Conversat`

**`RECORDING_SESSION_MODES`** = `frozenset({'shadow', 'dual_write', 'enforce'})`

**`_TERMINAL_RECORDING_SESSION_PHASES`** = `frozenset({'completed', 'failed', 'discarded'})`

**`_TRIGGER_END_TYPES`** = `{ProcessingTrigger.CLIENT_FINALIZE: 'user_initiated', ProcessingTrigger.SERVER_RECOVERY: 'silence_backstop', ProcessingT`


## class `LifecycleTransitionError(ValueError)`

Raised when an intent would reopen or otherwise violate a terminal lifecycle.

## class `RestoredRecordingRegistrationUnavailable(RuntimeError)`

Restore could not safely complete its recording obligation and metadata.

## class `FinalizationDispatchUnavailable(RuntimeError)`

A caller cannot be admitted to the durable finalization path safely.

## Functions

### `recording_session_mode() -> str`

Return the bounded recording-session rollout mode, defaulting to dual write.

### `create_in_progress_conversation(uid: str, conversation_data: dict[str, Any], *, idempotent: bool = False, server_batch_requested: bool = False, server_batch_continuation: bool = False) -> bool`

Create the one durable in-progress resource for a recording generation.

### `create_processing_conversation(uid: str, conversation_data: dict[str, Any], *, idempotent: bool = False) -> bool`

Create a server/import/merge conversation already admitted to processing.

### `create_completed_conversation(uid: str, conversation_data: dict[str, Any], *, idempotent: bool = False) -> bool`

Create a fully processed conversation without granting processors recreate authority.

### `ingest_sync_conversation(uid: str, incoming: dict[str, Any], *, candidate_id = None, target_id = None, recovery_checkpoint: dict | None = None)`

`@sync_phase('firestore')`

Admit a retained deterministic sync row and atomically append later chunks.

Enrichment follows persistence; filler remains recoverable under Show discarded.
Existing lifecycle fields are preserved by the transactional append.

### `persist_processed_conversation(uid: str, conversation_data: dict[str, Any], *, smart_merge_refresh: tuple[int, str] | None = None, expected_capture_group: tuple[str, int] | None = None, capture_group_notes_refresh: tuple[str, str] | None = None) -> bool`

`@sync_phase('firestore')`

Persist a processing result and report whether the conversation still exists.

``False`` means deletion or a newer sync transcript revision. Callers must stop before emitting
derived side effects such as webhooks or integration fanout.

### `persist_imported_conversation(uid: str, conversation_data: dict[str, Any]) -> bool`

Persist an externally completed immutable import through the lifecycle owner.

Create-if-absent: returns True when the conversation was created, False when it
already existed. Re-imports must not overwrite user edits (first import wins).

### `transition(uid: str, conversation_id: str, target: ConversationStatus, *, expected: ConversationStatus, extra_updates: dict[str, Any] | None = None, expected_fields: dict[str, Any] | None = None, allow_discarded: bool = False) -> bool`

Apply one typed status transition, failing closed on an invalid state.

Processing admission keeps its discard fence. Explicit user merges may
include completed discarded sources while preserving their verdict.

### `admit_processing(uid: str, conversation_id: str, *, extra_updates: dict[str, Any] | None = None) -> bool`

The single compare-and-swap admission point for finalization processing.

### `ensure_processing(uid: str, conversation_id: str) -> bool`

Make a claimed finalizer's expected state explicit without reopening terminals.

### `complete_server_batch_capture(uid: str, conversation_id: str, capture: Mapping[str, Any], job_id: str, dispatch_generation: int, lease_epoch: int, *, firestore_client: Any = None) -> str`

Atomically close a registered zero-preview capture and its leased job.

### `complete_orphan_batch_capture(transaction: Any, conversation_ref: Any, current: Mapping[str, Any], retained_patch: dict[str, Any], *, now: datetime) -> None`

Join a proven orphan's terminal capture to canonical batch registration.

The operator owns the surrounding transaction's closed-custody, privacy,
snapshot and job-absence reads. This owner supplies the same relevance and
Home-pending terminal metadata as normal server-batch finalization, without
finalization fanout or a second job. Exit: the canonical batch pipeline.

### `complete(uid: str, conversation_id: str) -> bool`

Close an admitted processing or merge generation exactly once.

### `close_oversized_in_progress_conversation(uid: str, conversation_id: str, *, quiet_for: timedelta | None = None, firestore_client: Any = None, recovery_fences: bool = False, recovery_cutoff: datetime | None = None) -> str`

Close a live-capture row that can never be finalized because it is at Firestore's 1 MiB ceiling.

The only lifecycle edge from ``in_progress`` straight to ``completed``, and
only for this case: the finalization binding grows the document, so the
normal ``in_progress -> processing`` admission is rejected on every attempt
and the row would stay invisible while each reconnect retried it. Content is
kept as-is; the row becomes a visible conversation without a generated
summary. Returns a bounded outcome token (``OversizedInProgressOutcome``).

### `rollback_processing_admission(uid: str, conversation_id: str) -> bool`

Return a failed synchronous finalization's admission to in_progress.

The HTTP finalize endpoints admit processing and then run the processor
inside the request itself, with no durable job for the reconciler to
replay. If that processor raises, the admission must be undone — otherwise
the conversation is stranded on ``processing`` forever and every client
shows a stuck "Processing" card. The compare-and-swap only rolls back a
generation that is still processing, so a concurrent completion, discard,
or newer generation always wins.

### `processing_admission_guard(uid: str, conversation_id: str, *, rollback_on_failure: bool = True)`

`@contextmanager`

Guard an inline (in-request) processing run against stranding its admission.

Wrap the synchronous ``process_conversation`` call with this; if it raises,
the lifecycle owner rolls the admission back to ``in_progress`` and re-raises.
A rollback error (e.g. the conversation was deleted mid-processing) is
logged instead of replacing the original processing exception.

While the guarded block runs, a daemon heartbeat renews the server-owned
admission lease (``processing_admitted_at``). A live — even slow — processor
therefore always looks fresh to the crash-orphan sweep and can never be
terminalized; only a processor that hard-crashes stops renewing, so its lease
ages out and the row becomes a recoverable orphan. The exact-generation fence
in ``complete_orphan_conversation`` is the second layer of defense.

### `fail_and_discard_processing(uid: str, conversation_id: str) -> bool`

Atomically close a still-current failed finalization generation.

A worker can exhaust its durable delivery budget while its conversation is
processing. The compare-and-swap fences a stale worker from hiding a newer
or already-completed generation.

### `reacquire_deferred_processing(uid: str, conversation_id: str) -> bool`

Atomically claim deferred ownership and renew the admission lease.

``deferred=True`` is also the ownership fence, so two concurrent first
opens cannot both launch enrichment. A completed deferred row is an
explicit failed-attempt terminal and may be reopened for retry.

### `recover_deferred_processing_failure(uid: str, conversation_id: str) -> bool`

Atomically re-arm deferred enrichment and expose a non-spinning terminal.

The paired status/flag mutation belongs here rather than in a router so a
partial recovery write cannot strand a row in ``processing`` while the
stale sweep intentionally excludes deferred conversations.

### `begin_merge(uid: str, conversation_id: str) -> bool`

### `discard(uid: str, conversation_id: str) -> None`

Discard is terminal and deliberately cannot be undone by a generic write.

### `rule_discard_outcome(uid: str, conversation_id: str, relevance_decision: dict[str, Any], *, expected_sync_content_revision: Optional[int] = None) -> str`

Report whether the rule discard wrote, was already stored, or was refused.

### `discard_by_relevance(uid: str, conversation_id: str, relevance_decision: dict[str, Any], *, expected_sync_content_revision: Optional[int] = None) -> bool`

A relevance verdict reached after the fact; never overrides a restore.

### `restore_discarded(uid: str, conversation_id: str) -> bool`

Register recording debt before an explicit restore makes the row visible.

### `open_recording_session(uid: str, recording_session_id: str, proposed_conversation_id: str, *, firestore_client: Any = None, include_conversation_snapshot: bool = False) -> dict[str, Any]`

Open or resume a durable session through the single lifecycle owner.

Shadow mode observes binding conflicts while preserving the legacy proposed
route. Enforce mode fails closed to the canonical durable conversation.

### `record_recording_session_event(uid: str, recording_session_id: str, conversation_id: str, phase: recording_sessions_db.RecordingPhase, *, firestore_client: Any = None) -> dict[str, Any] | None`

Persist and return an ordered client envelope, discarding stale callbacks.

### `renew_live_recording_session_lease(uid: str, recording_session_id: str, conversation_id: str, *, firestore_client: Any = None) -> bool`

Keep an actively audio-producing recording fenced from stale recovery.

### `tombstone_recording_session(uid: str, recording_session_id: str, conversation_id: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

Terminally close an empty listen generation before its row is deleted.

### `delete_empty_recording_conversation(uid: str, conversation_id: str, recording_session_id: str | None, *, recovery_cutoff: datetime | None = None, require_expired_recording_lease: bool = False, firestore_client: Any = None, allow_empty_server_batch: bool = False, transaction_guard: Any = None) -> bool`

Delete only a still-empty listen generation and tombstone it atomically.

### `open_live_recording_session(uid: str, recording_session_id: str, proposed_conversation_id: str, *, firestore_client: Any = None) -> dict[str, Any]`

Open a live binding or require a fresh generation for a missing old row.

A recording-session document can outlive a deliberately deleted empty
conversation. Such a binding is a tombstone, never an authority to create
the old conversation ID again.

### `claim_finalization_fanout(job_id: str, dispatch_generation: int, lease_epoch: int, *, expected_discarded: bool = False, firestore_client: Any = None) -> jobs_db.FinalizationFanoutClaim`

Claim the durable external-integration fanout through the lifecycle owner.

### `complete_finalization_fanout(job_id: str, dispatch_generation: int, lease_epoch: int) -> bool`

Persist completion only after the idempotency-keyed fanout succeeds.

### `complete_discarded_server_batch_fanout(uid: str, conversation_id: str, job_id: str, dispatch_generation: int, lease_epoch: int) -> bool`

Close a discarded zero-preview fanout; the still-bound parent leaves processing.

### `complete_fenced_finalization(job_id: str, dispatch_generation: int, lease_epoch: int) -> bool`

Close a current finalization lease when durable state fenced its fanout.

### `request_finalization(uid: str, conversation_id: str, *, has_byok_keys: bool, trigger: ProcessingTrigger = ProcessingTrigger.CAPTURE_END, extra_updates: Mapping[str, Any] | None = None, require_cloud_tasks: bool = False, client_kind: object = 'unknown', app_build: object = 'unknown', recovery_cutoff: datetime | None = None, require_expired_recording_lease: bool = False, firestore_client: Any = None, expected_update_time: datetime | None = None, backfill_run_id: str | None = None, expected_session_revision: str | None = None) -> dict[str, Any]`

Atomically admit finalization and choose its sole durable handoff route.

### `get_finalization_status(uid: str, conversation_id: str) -> dict[str, Any] | None`

Return the authoritative, privacy-safe state for this conversation's job.

### `close_stuck_backfill_noise(uid: str, conversation_id: str, *, expected_revision: str, cutoff: datetime, expected_session_revision: str | None, run_id: str, firestore_client: Any = None) -> str`

Lifecycle owner for the operator's approved metadata-only close.

### `restore_stuck_backfill_noise(uid: str, conversation_id: str, *, expected_closed_revision: str, run_id: str, firestore_client: Any = None) -> None`

Restore only the unchanged metadata generation closed by this run.

### `close_no_speech_capture(uid: str, conversation_id: str, *, expected_revision: str, run_id: str, speech_seconds: float, audio_seconds: float, firestore_client: Any = None, expected_privacy_generation: int | None = None) -> str`

Lifecycle owner for the reversible no-speech terminal.

The caller has already proven strict-VAD speech below ten seconds on the
retained audio. Audio and content are untouched; the marker records the
prior lifecycle fields for the operator undo.

### `commit_v3_projection(uid, token, recordings, existing, rows, cache, *, clear_pending = True, remove = (), retire = None, key = 'builder')`

The lifecycle owner delegates the atomic derived-row/claim transaction.

## Internal functions

### `_status_value(status: ConversationStatus | str | None) -> str`

### `_require_status(data: Mapping[str, Any], *allowed: ConversationStatus) -> None`

### `_reserve_batch_live_capture(uid: str, conversation_data: dict[str, Any], *, server_batch_requested: bool = False, server_batch_continuation: bool = False) -> None`

`@set_data_protection_level(data_arg_name='conversation_data')`

### `_processing_lease_renewal_interval() -> float`

Seconds between admission-lease renewals for a live synchronous processor.

Renewed well within the crash-orphan recovery floor, so a processor that is
still alive always looks fresh to the sweep and can never be terminalized,
while a hard-crashed processor stops renewing and its lease ages out.

### `_run_processing_lease_heartbeat(uid: str, conversation_id: str, *, stop_event: threading.Event, wait, renew, interval: float) -> None`

Renew the admission lease until the guarded block signals stop.

``wait`` is ``stop_event.wait``: it returns ``True`` the moment the processor
finishes (or raises), so the loop exits without a trailing renewal. Returning
``False`` means the interval elapsed with no stop signal -> renew the lease.
A persistent renewal error stops the heartbeat so a failing write cannot hot-loop.

### `_discard_unreferenced_audio(uid: str, conversation_id: str, deleted_conversation: Mapping[str, Any]) -> None`

Reclaim private-cloud bytes the deleted row was the last owner of.

Emptiness here means no transcript segments, no photos and no ``has_content``
— it never consults ``audio_files``. A generation whose STT produced nothing
because the provider was failing is therefore deleted with real audio still
registered on it, and those bytes are the only surviving copy of that
recording, so they stay: the row is gone either way, and retained chunks can
still be reprocessed or restored. Only a generation that never registered any
audio can be leaving chunks nothing will ever reference again (#11742).

### `_finalization_decision_state(conversation: Mapping[str, Any], conversation_id: str) -> FinalizationDecisionState`

### `_finalization_admission(conversation: Mapping[str, Any], conversation_id: str) -> jobs_db.FinalizationAdmission`

Run the pure reducer against the transaction's authoritative snapshot.

### `_record_ledger_end(uid: str, conversation_id: str, trigger: Any, firestore_client: Any) -> None`

Stamp the ledger with the server-known end at the instant its intent is accepted.

### `_ledger_terminal(uid: str, conversation_id: str, stage: str, *, firestore_client: Any = None, **fields: Any) -> None`

Record a reversible hide as the capture's ledger terminal, after the real close commits.

Fenced like every ledger write: nothing is written for a conversation
deleted since the close, or for an account being wiped. A later restore
needs no ledger undo: the restored capture's next real transition re-opens
the row with its own higher source revision.
