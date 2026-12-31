# `utils.committed_capture`

<small>`utils/committed_capture.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/committed_capture.py)</small>

Committed live-capture proof producer state; pure, no storage or network deps.

A committed envelope claims coverage only for transcript segments that the
transcript transaction itself committed, anchored to the receipt runs that
carried their audio. The emitted envelope carries capture identity and
positions only — never text, uid, row ids, or segment ids. In process memory
the map keys pending notes by transcript segment id and acknowledgements by
conversation id; that state is per-session, bounded, and never persisted or
logged. Receipt-only evidence is produced
elsewhere; this map never fabricates coverage it did not observe.

**`MAX_COMMITTED_RUNS`** = `32`

**`MAX_LIFETIME_HISTORY`** = `16`

**`MAX_TRANSCRIPT_NOTES`** = `512`

**`MAX_WORD_NOTE_INTERVALS`** = `256`

**`MAX_ACK_GENERATIONS`** = `16`

**`MAX_WALL_ANCHOR_DRIFT_SECONDS`** = `2.0`

**`MAX_RUN_DURATION_SECONDS`** = `30.0`

**`PROOF_KIND`** = `'committed_transcript_v1'`


## class `CommittedCaptureMap`

Receipt-anchored source-frame runs plus transcript sample notes for one socket.

### `__init__(self) -> None`

### `accept(self, claim: dict | None, *, sample_start: int, sample_count: int, rate_hz: int, receipt_wall_time: float | None) -> None`

### `remember_transcripts(self, segments: Iterable[dict]) -> None`

### `committed_snapshot(self, owner: str, segments: Iterable) -> dict | None`

### `acknowledge(self, owner: str | None, snapshot: dict | None) -> None`

**Internal methods**

### `_conflict(self) -> None`

### `_extend_history(self, root: str, epoch: int, ordinal: int, wall_start: float, wall_end: float, rate_hz: int) -> None`

### `_note_intervals(raw) -> tuple[tuple[int, int], ...] | None`

`@staticmethod`

### `_note_runs(self, note: tuple[int, int]) -> list[dict]`

### `_merge_run(tail: dict, run: dict) -> bool`

`@staticmethod`

### `_union_runs(runs: Iterable[dict]) -> list[dict]`

`@staticmethod`
