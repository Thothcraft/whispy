# `utils.sync.recording_session_target`

<small>`utils/sync/recording_session_target.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/recording_session_target.py)</small>

Bind an unbound safety-WAL upload to the live conversation it belongs to.

``/v4/listen`` stamps ``external_data.recording_session_id`` with the client
recording id. Binding also requires source, device, lock state, and full audio
interval containment with bounded edge allowance. A client id can outlive
server-side silence rollover; the bounded interval prevents a spanning WAL
from binding to the earlier generation.
No unique match keeps today's temporal assignment.

**`_CANDIDATE_LIMIT`** = `5`

**`TRAILING_AUDIO_SECONDS`** = `60`


## Functions

### `clean_text(value: Any) -> str`

### `source_value(source: Any) -> str`

### `unix_seconds(value: Any) -> float | None`

### `select_recording_session_target(rows: Sequence[Mapping[str, Any]], recording_session_id: str, *, source: Any, client_device_id: str | None, is_locked: bool, audio_start_seconds: float | None = None, audio_end_seconds: float | None = None) -> str | None`

Return the one conversation id that is safe to treat as an explicit target.

Zero matches, an ambiguous id, a provenance mismatch, or an audio interval
that crosses a generation boundary keeps the existing unbound sync path.

### `resolve_recording_session_sync_target(uid: str, recording_session_id: str | None, source: Any, client_device_id: str | None, is_locked: bool, audio_start_seconds: float | None = None, audio_end_seconds: float | None = None, *, firestore_client: Any = None) -> str | None`

Look up the live conversation for this recording, or None to keep unbound sync.

A lookup failure is unbound sync, not a failed upload. Old clients omit the
id and never reach the query.

## Internal functions

### `_candidate_rows(uid: str, recording_session_id: str, *, firestore_client: Any = None) -> list[dict[str, Any]]`
