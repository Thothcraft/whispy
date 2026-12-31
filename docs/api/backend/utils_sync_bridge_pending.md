# `utils.sync.bridge_pending`

<small>`utils/sync/bridge_pending.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/bridge_pending.py)</small>

Bounded visibility of sync intake awaiting a same-capture live bridge.

This is independent of enrichment's quiet hold and of episode admission.
The deadline is never renewed by appends or retries; expiry is enforced by
readers as well as workers, so a lost worker cannot hide a recording forever.

**`FIELD`** = `'sync_bridge_pending'`

**`MAX_WAIT_SECONDS`** = `600`


## Functions

### `current_time() -> float`

### `hidden(row: Mapping[str, Any], *, now: float | None = None) -> bool`

### `hidden_from_default_detail(row: Mapping[str, Any]) -> bool`

Default detail reads preserve the same bridge/noise visibility as Home.

### `live_finalization_owns(row: Mapping[str, Any]) -> bool`

Open capture or a bound processing job owns live finalization.

A bare processing row can belong to sync's own retry; it must remain
reprocessable rather than waiting for a durable owner that does not exist.
