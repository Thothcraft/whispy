# `utils.sync.lanes`

<small>`utils/sync/lanes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/lanes.py)</small>

Authoritative fresh/backfill classification for Offline Sync uploads.

## class `SyncLane(str, Enum)`

- **`FRESH`** = `'fresh'`
- **`BACKFILL`** = `'backfill'`

## class `CaptureTimeTrust(str, Enum)`

- **`DEVICE_BOUND`** = `'device_bound'`
- **`LEGACY`** = `'legacy'`
- **`UNTRUSTED`** = `'untrusted'`

## class `SyncLaneDecision`

Decorators: `dataclass(frozen=True)`

- **`lane`** = `SyncLane`
- **`trust`** = `CaptureTimeTrust`
- **`reason`** = `str`
- **`oldest_capture_at`** = `Optional[float]`
- **`newest_capture_at`** = `Optional[float]`
- **`maximum_age_seconds`** = `Optional[int]`
- **`automatic_recovery_allowed`** = `bool`

## Functions

### `fresh_cutoff_seconds() -> int`

### `maximum_backfill_age_seconds() -> int`

### `capture_times_within_window(filenames: Iterable[str], lower: float, upper: float) -> bool`

### `classify_sync_lane(filenames: Iterable[str], *, client_device_id: Optional[str], now: Optional[float] = None, allow_legacy_fresh: bool = False) -> SyncLaneDecision`

Classify a whole upload batch; mixed batches conservatively become backfill.
