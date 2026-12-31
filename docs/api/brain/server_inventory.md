# `server.inventory`

<small>`server/inventory.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/inventory.py)</small>

Ordering rules for complete device inventory snapshots.

## Functions

### `is_newer_snapshot(incoming_revision: int, incoming_timestamp: str, current: dict) -> bool`

Require both monotonic revision and non-regressing device time.
