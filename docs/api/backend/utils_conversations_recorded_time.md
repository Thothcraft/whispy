# `utils.conversations.recorded_time`

<small>`utils/conversations/recorded_time.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/recorded_time.py)</small>

Pure audio bounds. A processing clock is never evidence of recorded duration.

**`SPAN_FIELDS`** = `('recorded_start', 'recorded_end', 'arrival_at', 'clock')`


## Functions

### `admitted_start(row: Mapping[str, Any]) -> datetime | None`

The recorded start known at admission: committed audio bounds, else the row clock.

### `recorded_span(started_at: datetime | None, segments: Sequence[Mapping[str, Any]]) -> tuple[datetime, datetime] | None`

### `is_late(span: tuple[datetime, datetime] | None, now: datetime) -> bool`

### `sync_recorded_end(row: dict, span: tuple[datetime, datetime] | None) -> datetime | None`

A sync intake receipt proves audio extent, including silent tails.

Older pure-WAL rows already used recorded ends. Live stubs/targets did not,
so without an intake receipt they can only contribute placed speech.

### `conversation_span(row: Any)`

Typed read, with lazy legacy derivation and no write/backfill side effect.

A live processing end never proves speech. Pure sync receipts include VAD
tails; otherwise placed transcript/frame offsets prove the recording. Empty
live stubs are points until audio arrives. Imported non-audio rows retain
their supplied extent. Arrival is metadata only.

### `segment_span(row: Any) -> tuple[datetime, datetime] | None`

Extent proven by placed transcript segments; a wall-clock envelope is not.

``conversation_span`` may derive a legacy row's end from ``finished_at``
when no placed segment proves the recording. That envelope is a coarse
hint, so a caller that needs captured-audio proof reads this instead and
refuses when either side has no placed segment. The typed
``recorded_start``/``recorded_end`` fields are deliberately ignored: they
are a stored envelope, not segment evidence.

### `segment_span_is_exact(row: Any) -> bool`

Whether every segment proves a position, so the extent is the whole row.

``recorded_span`` drops segments it cannot place: ``audio_alignment ==
'unplaced'``, non-finite offsets, and empty intervals. A caller that must
account for all of a row's speech reads this to refuse a row whose extent
covers only part of what it carries.

### `span_fields(row: Mapping[str, Any]) -> dict[str, Any]`

### `write_span(row: Mapping[str, Any], *, arrival_at: datetime | None = None) -> dict[str, Any]`

Recompute only from recording evidence, before transcript compression.

Full creates stamp server arrival once; partial writes carry the old arrival
through their transaction snapshot. Never use arrival to manufacture a span.

### `recorded_end(row: Mapping[str, Any]) -> datetime | None`

Recorded end for metadata admission; old end-only projections stay legacy.

Full rows use the typed span. Metadata-only legacy projections cannot
reconstruct an origin and retain their old end until the writer fixes them
forward; a creation/arrival timestamp never fabricates a recorded origin.

### `at_offset(base: datetime | None, offset: float) -> datetime | None`

Project an offset from a supplied recording origin, never from arrival.

## Internal functions

### `_placed_interval(segment: Mapping[str, Any]) -> tuple[float, float] | None`

The interval a segment proves, or ``None`` when it proves no position.

### `_timing_row(value: Any) -> Mapping[str, Any]`

Read recording evidence without serializing unrelated display content.

### `_normalized_segments(row: Any) -> list[Mapping[str, Any]]`

Segments as mappings, never the typed ``recorded_start``/``recorded_end``.

Both extent readers share this normalisation so they cannot drift. The
typed span fields are deliberately ignored here: a caller asking for
segment extent must not be answered by a stored envelope.
