# `utils.task_intelligence.conversation_capture`

<small>`utils/task_intelligence/conversation_capture.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/conversation_capture.py)</small>

Conversation extraction adapter for the universal Candidate lifecycle.

Keeping this boundary out of the conversation coordinator prevents task persistence
details from leaking into the already broad processing module and gives legacy test
harnesses one stable dependency seam.

**`WAKE_WORD_ADJUDICATION_ENABLED_ENV`** = `'WAKE_WORD_ADJUDICATION_ENABLED'`


## Functions

### `wake_word_adjudication_enabled() -> bool`

Return whether the LLM adjudicator may run.

Default on preserves today's behaviour. An operator turns it off without a
code deploy; the deterministic marker verdict then stands unchanged.

### `capture_enabled(uid: str) -> bool`

Return whether the universal Candidate capture path is available.

The released helper name is retained for conversation coordinator
compatibility. Authenticated ownership is checked by the route/store
boundaries; memory enrollment is not consulted here.

### `prepare_wake_word_capture_gate(uid: str, conversation: Any, people: Sequence[Any] = (), *, adjudicator: WakeWordAdjudicator = adjudicate_wake_word_invocations) -> WakeWordCaptureGate | None`

Run stage two exactly once when the deterministic matcher found an invocation.

### `canonical_fields(action_item: Any, conversation_id: str, transcript_segments: Sequence[Any] = ()) -> dict[str, Any]`

### `canonical_conversation_fields(action_item: Any, conversation: Any) -> dict[str, Any]`

### `process_before_legacy(uid: str, conversation_id: str, action_items: Sequence[Any], transcript_segments: Sequence[Any] = (), wake_word_gate: WakeWordCaptureGate | None = None) -> bool`

Capture every extracted item as a proposal the user must accept.

INVARIANT I1: conversation extraction never writes an ``action_item``. Each
item becomes a pending Candidate and reaches the task list only through an
explicit "Add to Tasks" gesture.

Policy rejection is handled per item, not per conversation. An item the
policy ignores is simply not proposed; it no longer drags its siblings onto
a writer that would bypass the user. This function therefore always reports
that it handled the extraction.

### `process_conversation_before_legacy(uid: str, conversation: Any, wake_word_gate: WakeWordCaptureGate | None = None) -> bool`

### `reconcile_after_legacy(uid: str, conversation_id: str, action_items: Sequence[Any], task_ids: Sequence[str]) -> None`

### `legacy_document_ids(uid: str, conversation_id: str, action_items: Sequence[Any]) -> list[str] | None`

Return order-independent write-mode IDs derived from each item's semantic content.

### `legacy_replacement_map(old_items: Sequence[dict[str, Any]], new_items: Sequence[Any], active_ids: Sequence[str]) -> dict[str, str]`

Link only an extraction-provided update target; text similarity never establishes identity.

## Internal functions

### `_record_wake_word_adjudication_outcomes(conversation_id: str, action_items: Sequence[Any], adjudication: WakeWordAdjudication) -> None`

### `_evidence_seconds(value: Any) -> float | None`

Clamp a segment offset to the non-negative range EvidenceRef accepts.

Segment offsets are relative to conversation start and audio-merge arithmetic
lands them marginally below zero (-1e-07 is common, whole seconds happen when a
synced file predates the conversation). Evidence offsets are absolute positions,
so the floor is zero rather than a validation error.

### `_conversation_evidence_ref(action_item: Any, conversation_id: str, transcript_segments: Sequence[Any] = ()) -> EvidenceRef`

### `_capture_decision(action_item: Any, conversation_id: str, transcript_segments: Sequence[Any] = (), wake_word_gate: WakeWordCaptureGate | None = None)`

### `_semantic_key(action_item: Any) -> str`

### `_semantic_occurrences(action_items: Sequence[Any]) -> list[tuple[Any, str, int]]`

### `_idempotency_key(conversation_id: str, semantic_key: str, occurrence: int, *, purpose: str = 'capture') -> str`
