# `utils.sync.record_token_lease`

<small>`utils/sync/record_token_lease.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/record_token_lease.py)</small>

Request-scoped custody fences; no upload state survives in a process cache.

**`P`** = `ParamSpec('P')`

**`R`** = `TypeVar('R', bound=Response)`


## class `UploadState(TypedDict)`

- **`uid`** = `str`
- **`cid`** = `str`
- **`session`** = `str`
- **`durable`** = `bool`
- **`no_append`** = `bool`
- **`late_observed`** = `bool`

## Functions

### `accepted_response(response: Response | None) -> bool`

### `custody_upload(fn: Callable[P, Awaitable[R]]) -> Callable[P, Awaitable[R]]`

### `async begin_upload(uid: str, cid: str | None, job_id: str, *, recording_session_id: str | None = None) -> None`

### `stored(paths: Sequence[str], archives: Sequence[str]) -> None`

### `handoff_committed() -> None`

A separate all-file protocol owns this 202, its revision and pending work.

Clear this wrapper's optional fence as unaccepted; it must neither require
its cohort archive nor rearm the live partial/provider coordinator.

### `async archive(fn: Archive, uid: str, paths: list[str], metadata: dict[str, Any]) -> list[str]`

### `owns_upload(uid: str, cid: str) -> bool`

## Internal functions

### `async _renew_after_append(uid: str, cid: str, state: UploadState | None) -> None`
