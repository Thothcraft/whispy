# `utils.conversations.finalizer`

<small>`utils/conversations/finalizer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/finalizer.py)</small>

Shared persisted-conversation finalizer for pusher and Cloud Tasks workers.

This is intentionally not callable from the listen WebSocket as a local
fallback.  Callers must first own a durable finalization job lease.

**`EPISODE_FINALIZE_TIMEOUT_SECONDS`** = `30.0`

**`EPISODE_CLOSE_TIMEOUT_SECONDS`** = `5.0`


## class `ServerBatchArchiveNotClosed(RuntimeError)`

The batch producer has not published the archive-close barrier.

## class `ConversationFinalizationError(RuntimeError)`

A persisted-conversation failure classified by its owning entrypoint.

Generic processing_failed wrappers retain their exception chain; absent
evidence of a transient cause, entrypoints apply the deterministic cap.

### `__init__(self, code: str)`

## class `ConversationFinalizationDisposition(str, Enum)`

- **`completed`** = `'completed'`
- **`fenced`** = `'fenced'`
- **`deferred`** = `'deferred'`
- **`discarded`** = `'discarded'`

## Functions

### `record_episode_finalized(uid: str, conversation_id: str, row: Any, **kwargs: Any) -> str`

Deferred import: the episodes overlay (and its Firestore transaction helpers) loads only
when a conversation actually finalizes, never at finalizer import.

### `async finalize_persisted_conversation(uid: str, conversation_id: str, language: str | None = None, *, finalization_job_id: str, dispatch_generation: int, lease_epoch: int, trigger: ProcessingTrigger = ProcessingTrigger.CAPTURE_END, final_attempt: bool = False) -> ConversationFinalizationDisposition`

Finalize persisted data once the caller has acquired the job lease.

The pusher WebSocket request already installs request-scoped BYOK context
before calling this helper.  Cloud Tasks never does, so it cannot silently
substitute platform credentials for a BYOK job.

`final_attempt` says the job has no retry left, so a failed external
integration delivery is dropped rather than dead-lettering the whole
conversation for a third-party endpoint that is down.

## Internal functions

### `_maybe_start_shadow(uid: str, conversation) -> None`

### `_save_summary_vector_fail_soft(uid: str, conversation) -> None`

Provider errors are counted by the writer; never propagate to finalization.

### `async _episode_after_finalization(uid: str, conversation_id: str, row: Any, trigger: ProcessingTrigger, *, absorbed_from: str | None = None) -> None`

Live episode bookkeeping after the job completed; never affects finalization.

Runs after ``complete_finalization_fanout``, so a slow or failing episode
update can neither delay nor fail the conversation (``utils/episodes``).

### `async _episode_at_finalization_start(uid: str, conversation_id: str, row: Any, trigger: ProcessingTrigger) -> None`

Close the live episode when the finalize starts; bounded, and never affects finalization.

### `async _episode_after_absorb(uid: str, donor_id: str, trigger: ProcessingTrigger) -> None`

### `_record_registration_required(row: dict[str, Any]) -> bool`

Retain required audio obligations; discarded and proven-empty rows have none.

### `async _register_before_notes_wait(uid: str, row: dict) -> None`

### `async _yield_live_member_notes(job_id: str, generation: int, lease_epoch: int)`

### `async _load_admitted_conversation(uid: str, conversation_id: str, finalization_job_id: str, dispatch_generation: int, lease_epoch: int, trigger: ProcessingTrigger) -> tuple[ConversationFinalizationDisposition | None, Any, Any]`

Read the durable conversation and admit it to processing.

Returns ``(disposition, data, conversation)``; a non-None disposition ends
finalization (a deleted row, or a row another owner moved on).
