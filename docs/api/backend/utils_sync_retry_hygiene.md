# `utils.sync.retry_hygiene`

<small>`utils/sync/retry_hygiene.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/retry_hygiene.py)</small>

Capture-mode retry caps for sync dispatch; the shared core lives in utils.capture.retry_cap.

## Functions

### `dispatch_cap(uid: str, owner: dict) -> RetryCap | None`

### `reconcile_dispatch_cap(uid: str, owner: dict[str, Any], epoch: int, current: Any, *, registry: Any, finalize: Callable[..., bool], kick: Callable[[], Any]) -> str | None`
