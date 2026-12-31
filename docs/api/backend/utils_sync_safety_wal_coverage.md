# `utils.sync.safety_wal_coverage`

<small>`utils/sync/safety_wal_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/safety_wal_coverage.py)</small>

Server-only live coverage, without client S1 claims.

Time overlap alone never authorizes a drop. A bounded energy-envelope probe must
establish a unique WAL-to-stored-audio clock offset. Otherwise preserve the WAL
and let transcript overlap dedupe run. All storage and WAV I/O runs in a worker.

**`RATE`** = `16000`

**`HOP`** = `1600`

**`MAX_SKEW`** = `90`

**`MARGIN`** = `1.0`

**`MAX_PCM_BYTES`** = `64 * 1024 * 1024`


## class `LiveCoverage`

Decorators: `dataclass`

- **`probes`** = `list[tuple[float, np.ndarray]]`
- **`offset`** = `float | None`

## Functions

### `energy_envelope(pcm: bytes) -> np.ndarray`

### `estimate_offset(wal: np.ndarray, wal_start: float, probes: list[tuple[float, np.ndarray]]) -> float | None`

Unique non-silent >=6-second fingerprint, searching at most +/-90 seconds.

Positive offset maps device WAL timestamps onto stored live timestamps.
Reject flat/silent, ambiguous/repeated and weak matches rather than assuming
receive-time and device clocks agree. Probe at most the first 20 WAL seconds.

### `uncovered_intervals(start: float, duration: float, coverage: list[tuple[float, float]], offset: float | None) -> list[tuple[float, float]]`

WAL-relative uncovered intervals, eroding coverage to keep boundary speech.

### `load_live_coverage(uid: str, row: dict, batch_start: float, batch_end: float) -> LiveCoverage`

One bounded listing/decode pass per conversation per job.

### `interval_envelopes_match(wal: np.ndarray, live: np.ndarray) -> bool`

Every bin must agree; a correlation of the opening cannot hide a dropout.

### `matched_coverage(wal: np.ndarray, start: float, offset: float, snapshot: LiveCoverage) -> list[tuple[float, float]]`

Six-second tiles each need their own full, non-silent envelope match.

### `cut_live_coverage(uid: str, row: dict, path: str, snapshot: LiveCoverage | None = None) -> tuple[list[str], str, float, int]`

### `async apply_safety_wal_coverage(uid: str, wav_paths: list[str], target_id: str | None, *, run_blocking: Callable[..., Awaitable[Any]], db_executor: Executor | None, storage_executor: Executor | None, job_ref: str, protected_paths: Collection[str] = (), capture_partition: dict[str, Any] | None = None) -> tuple[list[str], set[str]]`

## Internal functions

### `_materialize(path: str, intervals: list[tuple[float, float]], offset: float) -> list[str]`

### `_read_wal_envelope(path: str) -> np.ndarray | None`
