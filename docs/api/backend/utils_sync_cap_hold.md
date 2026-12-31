# `utils.sync.cap_hold`

<small>`utils/sync/cap_hold.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/cap_hold.py)</small>

Encrypted, owner-scoped pre-STT holds. Pending audio has no application TTL.

The manifest is written only after upload succeeds. A failed hold fails the
upload/job, so the client never receives success for audio we did not retain.

**`COLLECTION`** = `'stt_cap_holds'`

**`SUMMARY_COLLECTION`** = `'stt_cap_hold_summary'`

**`AUDIO_CHUNK_BYTES`** = `1024 * 1024`

**`RETAINED_NEXT_ATTEMPT_AT`** = `253402300799`


## Functions

### `holds(uid: str) -> Any`

### `summary_ref(uid: str) -> Any`

One running total of audio still in ``held``. Card and settings read this doc.

### `whole_seconds(value: Any) -> int`

### `pending_holds(uid: str, *, limit: int = 10) -> list[Any]`

### `capture_identity(path: str, metadata: dict[str, Any]) -> str`

### `describe(path: str, metadata: dict[str, Any]) -> tuple[str, float, dict]`

### `upload_held_audio(uid: str, path: str, identity: str, metadata: dict, *, immutable: bool = False, live_size_limit: int | None = None, rpc_timeout: float = 10.0) -> dict`

### `hold_started_at(metadata: dict) -> int | None`

Stored recording start; raw metadata remains the capture identity.

### `hold_manifest(fields: dict, seconds: float, now: float, started_at: int | None) -> dict`

### `summary_after(current: dict | None, delta_seconds: float, delta_count: int) -> dict`

### `remaining_seconds(row: dict) -> float`

Pending source seconds, then pending frozen pieces once VAD is planned.

Failed reconciliation remains waiting and retained. Successful/silent pieces
cease contributing as soon as their transcribed receipt is fenced in.

### `read_held_audio_summary(uid: str) -> dict`

Held-audio summary document.

Module-level so the Firestore read probe attributes the get to this
function rather than a lambda or the request-memo wrapper.

### `ensure_summary(uid: str) -> dict`

Resume a fenced, bounded migration before any hold mutation proceeds.

Repeated reads in one request share the per-request memo. A version-2
document is the fast path; an older document still migrates before the
memo stores the finished total.

### `hold_segment(uid: str, path: str, metadata: dict[str, Any], *, receipt: dict | None = None) -> float`

### `claim(uid: str, ref: Any, now: float) -> dict[str, Any] | None`

### `read_audio(uid: str, row: dict[str, Any], path: str) -> None`

`@object_get_reader(Reader.SYNC_RECOVERY)`

### `metadata(uid: str, row: dict[str, Any]) -> dict[str, Any]`

`@object_get_reader(Reader.SYNC_RECOVERY)`

### `release(uid: str, ref: Any, token: str) -> None`

### `async hold_capture_if_exhausted(uid: str, paths: list[str], source: ConversationSource, *, receipts: dict | None = None, source_frame_maps: dict | None = None, early_capture_offsets: dict[str, float] | None = None, admission: dict | None = None, dispatch_path: DispatchPath = DispatchPath.SYNC_V1, **context: Any) -> bool`

### `defer_segment(uid: str, path: str, metadata: dict, response: dict, lock: Any) -> None`

Report a durable late hold to both coordinators, never as silence.

### `checkpoint(uid: str, ref: Any, token: str, updates: dict) -> bool`

### `recovery_cooldown(uid: str) -> bool`

### `renew(uid: str, ref: Any, token: str, now: float) -> bool`

### `recovery_directory(uid: str) -> TemporaryDirectory`

## Internal functions

### `_exists(uid: str, identity: str) -> bool`

### `_ensure_held_audio_summary(uid: str) -> dict`

Fenced migration. Creators and checkpoints wait for version 2.

A short summary lease keeps concurrent initializers out of the 400-row
transactions. Every page fences its owner and cursor together with listing
backfill. An expired initializer can be replaced without rescanning
completed pages.

### `_publish(uid: str, identity: str, seconds: float, fields: dict, started_at: int | None = None) -> bool`

### `_finish(identity: str, seconds: float, reason: str, receipt: dict | None, created: bool) -> float`

### `async _hold_capture(uid: str, path: str, metadata: dict, reason: str, receipt: dict) -> None`

### `_read_single_audio(uid: str, row: dict[str, Any], path: str) -> None`

### `_read_source_slice(uid: str, row: dict[str, Any], path: str) -> None`
