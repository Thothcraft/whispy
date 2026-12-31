# `utils.sync.cap_hold_lifecycle`

<small>`utils/sync/cap_hold_lifecycle.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/cap_hold_lifecycle.py)</small>

Lightweight sink registry shared by listen and pusher shutdown paths.

**`SHUTDOWN_DELIVERY_SECONDS`** = `28.0`


## Functions

### `async flush_active(*, timeout: float = 30.0) -> None`

Both listen and pusher lifespans flush tails before shared IO teardown.

### `observe_publication(task: asyncio.Task[Any]) -> None`

Observe a sink-owned publication even when its socket owner was cancelled.
