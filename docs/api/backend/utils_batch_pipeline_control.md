# `utils.batch_pipeline.control`

<small>`utils/batch_pipeline/control.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/control.py)</small>

Owner-hash rings and per-class virtual service; no fleet-wide writer.

**`PULL_LIFT_WINDOW_SECONDS`** = `30.0`


## Functions

### `field(priority: int, name: str) -> str`

### `read_control(tx: Transaction, key: str) -> dict`

### `frontier_hint_field(priority: int) -> str`

### `activate(tx: Transaction, control: dict, priority: int, now: float, key: str | None = None) -> None`

### `consume_frontier_hint(tx: Transaction, control: dict, priority: int, now: float) -> bool`

End a hinted activation at the shard's pull; lift only if the pull beat the re-seed.

Returns whether it lifted. The caller's control put clears the marker either way.

### `migrate_legacy(tx: Transaction, now: float) -> None`

One-time bounded transfer of pre-sharding metadata; never touches content.
