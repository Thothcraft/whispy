# `utils.sync.assignment_telemetry`

<small>`utils/sync/assignment_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/assignment_telemetry.py)</small>

Fixed-cardinality metadata for sync assignment telemetry.

**`CREATED_UNKNOWN_REASONS`** = `('lookup_failed', 'page_cap', 'no_device', 'extent_outside_incoming', 'candidate_unread', 'invalid_extent', 'observation`


## Functions

### `created_sync_row_observation(rows: list[dict], result: dict, incoming: dict, *, lookup_complete: bool, lookup_incomplete_reason: str | None = None, candidates_read: bool = True) -> dict`

Describe a new row using only metadata already read by assignment.

Empty live stubs count too: lack of transcript content is not proof that a
row is absent. A positive overlap is a violation even on an incomplete read;
only a complete lookup covering the committed extent can prove clear.

### `lineage_span_delta_bucket(stamp_fallback: bool, live_target_id: Optional[str], current: Optional[dict], result: dict) -> str`

Fixed extent-growth bucket for a stamp-fallback append to the explicit live row.

Growth compares row ``started_at``/``finished_at`` only — never transcript
sums, ids or text. A rollover elsewhere leaves the live extent unchanged,
which is a zero growth, not a stretch of the new sync row.

## Internal functions

### `_row_epoch(value: Any) -> float`
