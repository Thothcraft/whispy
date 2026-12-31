# `routers.listen.conversations`

<small>`routers/listen/conversations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/conversations.py)</small>

Durable conversation ownership and lifecycle for a live listen session.

**`STALE_IN_PROGRESS_RECOVERY_AGE_SECONDS`** = `3600`

**`ROTATION_RETRY_SECONDS`** = `60`

**`ROTATION_SEAL_ATTEMPTS`** = `5`

**`ROTATION_SEAL_BACKOFF_SECONDS`** = `15`

**`RECORDING_SESSION_LEASE_RENEW_INTERVAL`** = `timedelta(minutes=1)`


## class `LiveConversationController`

Own the recording-session to conversation mapping for one WebSocket.

### `__init__(self, host: Any, *, clock: Callable[[], datetime] | None = None) -> None`

### `batch_producer_token(self, conversation_id: str) -> str | None`

### `async disconnect_batch_producer(self, conversation_id: str, *, reason: str | None) -> str`

### `note_audio_activity(self) -> None`

Renew the active recording fence at most once per minute.

### `send_conversation_session(self, binding: dict[str, Any], recording_session_id: str, *, status: str = 'in_progress')`

### `async emit_recording_lifecycle_event(self, conversation_id: str, phase: str) -> None`

### `on_conversation_processed(self, conversation_id: str) -> None`

### `on_conversation_processing_started(self, conversation_id: str) -> None`

### `async schedule_finalization(self, conversation_id: str) -> bool`

### `async process_conversation(self, conversation_id: str) -> bool`

### `async create_new_in_progress_conversation(self, *, rollover: bool = False, supersede: str | None = None) -> None`

Open the next recording generation.

``supersede`` names a live recording a v3 rotation retires: the create never resumes a
continuation (that would return the same row) and moves the origin's pointer to the successor.

### `async rollover_after_transcript_decode_failure(self) -> None`

Move live speech first, then finalize the displaced generation normally.

This also covers multi-channel sessions, which have no lifecycle sweep.
Finalization outlives socket teardown and cannot block the persist loop.

### `async prepare(self) -> Optional[str]`

### `async process_pending(self, timed_out_id: Optional[str]) -> None`

### `async recover_stale_in_progress(self) -> None`

Recover one durable page; refusals never pin the reconnect queue.

### `async drain_rotations(self) -> None`

Teardown: one last seal attempt for every retired recording; the rest wait for stale recovery.

### `async lifecycle_loop(self) -> None`

### `async send_last_conversation(self) -> None`

**Internal methods**

### `async _claim_batch_producer(self, conversation_id: str, row: dict[str, Any]) -> bool`

### `async _renew_batch_producer(self, conversation_id: str) -> bool`

### `async _persist_policy_and_arm_quiet_check(self, conversation_id: str) -> bool`

### `async _continuity_row(self, row: dict[str, Any]) -> dict[str, Any]`

### `async _continuation(self, proposed: dict[str, str] | None = None) -> dict[str, str] | None`

### `async _resume_continuation(self, pointer: dict[str, str]) -> bool`

### `async _recording_session_event(self, recording_session_id: str, conversation_id: str, phase: str)`

### `_adopt_capture_timeline(self, conversation_id: str, started_at: Any) -> None`

Track the audio-timeline v2 origin for a conversation this session owns.

A resumed conversation reuses its persisted ``started_at`` as the
projection origin; that row is never admitted as v2 — the adopted
origin carries ``pinnable=False`` so no later batch pins the v2 marker
or rewrites ``started_at`` on it. A conversation created fresh by this
session waits for its first accepted audio frame, which the receiver
pins as the (pinnable) origin. A ``started_at`` that cannot be parsed
(datetime, number, or ISO string) locks the row to legacy projection:
it never falls through to a fresh pin.

### `async _refresh_speakers(self, conversation_id: str, **kwargs: Any) -> None`

### `async _persist_speaker_diagnostics(self, conversation_id: str) -> None`

### `async _notify_recording_close(self, conversation_id: str) -> None`

### `_should_report_no_audio_teardown(self) -> bool`

Multi-channel session (phone calls today) that never sent a first audio byte.

### `_active_speaker_scope(self) -> Optional[str]`

### `async _active_calendar_meeting(self) -> dict[str, Any] | None`

### `async _finalize_isolated(self, finalize: Callable[[str], Awaitable[bool]], conversation_id: str, *, stage: str) -> None`

Finalize one earlier conversation without letting its failure end the live session.

process_pending runs as a supervised finite task, so an exception escaping it is a
supervisor crash that tears down the socket. A conversation whose finalization write
fails every time (a document already at Firestore's 1 MiB limit) was retried by each
reconnect and ended each session seconds after it started, so the client reconnected
in a loop and its live transcription never ran. A transient failure (contention, an
expired transaction) keeps the row's status for the next session's sweep; unrelated rows
in the same sweep still run. A rejection at the 1 MiB ceiling is permanent, so that row
goes to ``_close_oversized`` instead of being retried by every reconnect.

### `async _close_oversized(self, conversation_id: str, *, stage: str) -> None`

Terminalize a row whose finalization can never commit because it is at the 1 MiB ceiling.

Retrying is pointless (the binding write grows the document) and the row
would stay ``in_progress``, invisible to the user, while every reconnect
retried it. The lifecycle owner closes it as a kept, completed
conversation with its transcript intact; its own fences decide, and any
refusal leaves the row exactly as it was.

### `_occasion_span_exceeded(self, conversation: dict[str, Any]) -> bool`

### `async _occasion_attach_target(self) -> Optional[str]`

### `_skipped_for_producer(self, conversation: dict[str, Any]) -> bool`

### `_v3_rotation_due(self, conversation: dict[str, Any]) -> bool`

A v3 recording does not define a conversation, so a long one seals at a pause.

Its transcript, and the conversation derived from it, then appear during the capture.
Legacy rows are one conversation per recording and never rotate.

### `async _rotate_v3_recording(self, previous_id: str) -> None`

Move live audio to a successor first, then seal the previous recording.

The order of rollover_after_transcript_decode_failure: once the binding switches, the
archive retargets any frame still addressed to the previous id, so its custody is final
before it seals. A failed successor keeps the current recording and backs off.

### `async _clear_failed_successor(self, previous_id: str, strays: dict[str, str], failed: BaseException) -> None`

Best effort after a failed create: point Redis back and delete each bound, empty successor.

Audio binds only to current_conversation_id, which never named a stray, so a stray has no
audio even if a frame meanwhile carried its recording_session_id. Its close barrier is
published first: the delete only accepts a closed, never-received batch row. Neither step
may mask the create's error.

### `async _seal_rotated(self, *, final: bool = False) -> None`

Seal retired recordings until a seal is admitted, with bounded backoff.

After ROTATION_SEAL_ATTEMPTS, or at teardown (``final``), the row is left in_progress for
recover_stale_in_progress on a later listen connection (rows quiet for an hour). The quiet
check its create armed does not admit it: v3 recordings carry terminal_no_derived_effects.

### `async _seal_rotated_recording(self, conversation_id: str) -> bool`

## Functions

### `resolve_onboarding_provenance_marker(host: Any) -> Optional[str]`

The onboarding-provenance marker consumed by the daily memory sweep
(the conversation processor) must reflect the runtime's own
onboarding-admission decision (``host.onboarding_session_id``), not
``OnboardingHandler.session_id``: the handler mints its own fallback id
whenever none is supplied (utils/onboarding.py), so a Settings speech-
profile redo — which runs the same question handler but intentionally
clears the runtime's admission id — must not be re-tagged as onboarding
provenance just because the handler picked an id for itself.
