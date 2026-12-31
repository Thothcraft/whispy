# `database.listen_continuations`

<small>`database/listen_continuations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/listen_continuations.py)</small>

Metadata-only continuation pointers; the original recording binding is immutable.

## Functions

### `calendar_continuity_row(uid: str, row: Mapping[str, Any], *, firestore_client: Any = None, transaction: Any = None) -> Mapping[str, Any]`

Resolve an existing identity and cache its window on the persisted row.

Transaction callers defer the cache write until every admission read is done.
Lifecycle polls use their own transaction so caching cannot overwrite newer
external metadata or stamp a meeting identity that changed since the poll.

### `resolve_live_continuation(uid: str, origin_id: str, *, source: str, device_id: str | None, now: datetime, timeout: int, proposed: Mapping[str, str] | None = None, firestore_client: Any = None, language: str | None = None, allow_server_batch: bool = True) -> tuple[dict[str, str] | None, dict[str, str] | None]`

Read or atomically adopt a persisted continuation without rebinding its origin.

A proposal must already have its conversation and recording binding persisted.
Contending proposals converge on the first still-resumable generation. The
lifecycle owner cleans up an unexposed losing proposal through fenced deletion.
No transcript is read, decoded, or rewritten here.

### `supersede_live_continuation(uid: str, origin_id: str, *, previous_id: str, proposed: Mapping[str, str], own_ids: Iterable[str] = (), firestore_client: Any = None) -> str`

Move an origin's continuation from a rotated recording to its persisted successor.

Only a pointer that names the retired recording, one of this socket's own recordings, or
nothing moves, so a reconnect resumes the successor. Returns moved, absent or other_owner.

## Internal functions

### `_read_calendar_window(uid: str, row: Mapping[str, Any], client: Any, transaction: Any = None) -> Mapping[str, Any]`
