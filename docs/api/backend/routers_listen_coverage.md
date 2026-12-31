# `routers.listen.coverage`

<small>`routers/listen/coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/coverage.py)</small>

Post-commit adapter from S1 snapshots to L1's coverage authority.

No receipt-only envelope is sufficient. Call only after the segment transaction
returns its durable LiveTranscriptMerge; a ledger failure withholds custody ACKs.

## Functions

### `record_committed(uid: str, conversation_id: str, snapshot: dict[str, Any] | None, *, recording_session_id: str | None = None, device_id: str | None = None) -> list[CaptureCommittedEvent]`

Persist exact committed S1 runs before returning any acknowledgements.

### `async publish_committed(host: Any, conversation_id: str, snapshot: dict[str, Any] | None) -> None`

Queue coverage after the segment write; release it at the audio window.

### `committed_snapshot(host: Any, conversation_id: str, segments) -> dict`

## Internal functions

### `async _publish_committed(host: Any, conversation_id: str, snapshot: dict[str, Any]) -> None`
