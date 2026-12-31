# `utils.sync.wal_audio_coverage_metrics`

<small>`utils/sync/wal_audio_coverage_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/wal_audio_coverage_metrics.py)</small>

Content-free, bounded diagnostics for the pre-STT proof matcher.

**`REASONS`** = `frozenset({'none', 'unparseable', 'degraded', 'truncated', 'overflow', 'evidence', 'geometry', 'error'})`


## Functions

### `bounded_reason(reason: object) -> str`

### `record_coverage_outcome(status: object, reason: object) -> None`

## Internal functions

### `_shared_counter(name: str, doc: str, labels: list[str]) -> Any`
