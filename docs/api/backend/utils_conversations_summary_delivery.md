# `utils.conversations.summary_delivery`

<small>`utils/conversations/summary_delivery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/summary_delivery.py)</small>

Content-free summary debt metadata and post-commit receipts.

Presence means an overview or a rendered section body. Titles, actions and
calendar events alone never discharge the summary obligation.

**`PROJECTION_DEBT_ENV`** = `'SUMMARY_PROJECTION_DEBT_ENABLED'`

**`MAX_EMPTY_REARMS`** = `2`

**`EMPTY_BLOCKED_REASON`** = `'empty_output_exhausted'`

**`EMPTY_LIFETIME_BLOCKED_REASON`** = `'empty_output_lifetime_exhausted'`

**`EMPTY_BLOCKED_REASONS`** = `frozenset({EMPTY_BLOCKED_REASON, EMPTY_LIFETIME_BLOCKED_REASON})`

**`RECEIPTS`** = `Counter('omi_summary_terminal_total', 'Fenced durable summary outcomes', ['lane', 'reason', 'structured_present'])`

**`LATENCY`** = `Histogram('omi_accept_to_summary_seconds', 'Acceptance to first durable summary', ['lane'], buckets=(30, 60, 120, 300, 6`

**`CLOSED_LATENCY`** = `Histogram('omi_closed_to_summary_seconds', 'First durable summary after both server acceptance and last speech', ['lane'`

**`DEBT`** = `Gauge('omi_summary_debt_overdue', 'Overdue summary debt in the bounded repair window')`

**`OLDEST`** = `Gauge('omi_summary_debt_oldest_age_seconds', 'Oldest overdue summary debt observed by repair')`

**`SAMPLED_AT`** = `Gauge('omi_summary_debt_sample_timestamp_seconds', "Timestamp of this replica's bounded debt sample")`

**`EXPIRED_SEEN`** = `Gauge('omi_summary_debt_expired_seen', 'Rows skipped as expired in the last claimed repair tick')`

**`REPAIR`** = `Counter('omi_summary_debt_repair_total', 'Summary debt repair tick outcomes', ['outcome'])`

**`REPAIR_DISCOVERY`** = `Counter('omi_summary_debt_repair_discovery_total', 'Summary debt repair discovery and redrive observations', ['phase', '`

**`NEAR_EXPIRY_ADMITTED`** = `Gauge('omi_summary_debt_near_expiry_admitted', 'Successful urgent redrives in the last claimed repair tick')`


## class `SummaryRepairSuperseded(RuntimeError)`

A repair lost eligibility or its transcript generation; acknowledge its wake.

### `__init__(self, message: str, *, retry_revision: int | None = None)`

## class `SummaryOutputUnavailable(RuntimeError)`

A kept first-summary run returned no usable summary; retain its debt.

## Functions

### `processing_fenced(existing: Row) -> bool`

### `repair_fenced(existing: Row) -> bool`

### `field(value: Any, name: str, default: Any = None) -> Any`

### `present(structured: Any) -> bool`

### `rearm_on_revision_change(existing: Row, write: Row, *, now: float | None = None) -> None`

Recompute exhausted debt inside the transaction that advances transcript content.

Use the pipeline's existing revision, not wall-clock updates or a replay of
the same transcript. Keeping this transition with the content write also
recovers exhausted rows created before this escape hatch existed. Two
lifetime re-arms permit at most three three-call empty-output budgets.

### `prepare(data: Row, uid: str, *, now: float | None = None) -> None`

Called on plaintext inside the existing write codec: zero reads.

### `projection_debt_enabled(*, environ: Mapping[str, str] | None = None) -> bool`

Default on; false restores the pre-fix behavior for batch projections.

### `stamp_projection_debt(write: Row, *, now: float | None = None, allow_existing_title: bool = False) -> bool`

Stamp first-summary debt when a batch projection lands a transcript on an untitled row.

A batch row that completes with no title never passes through the
server-minimum intake path, so it carries no debt: Home hides it and the
repair refuses it as ``unknown_provenance``. The projection is the only
write that sees the transcript land, so it stamps the same obligation the
intake minimum would have. Rows that already carry armed debt or a summary,
curated rows, discards, below-floor clips, blocked rows and local-only rows
are untouched.

The bounded Home repair can allow an existing generated title after
checking the stored card and confirming its summary body is missing.

The stamp records the row-level ``summary_title_provenance`` only. It does
not write ``structured.title_provenance``: ``is_server_minimum`` gates
apps, goals, memories, folders and vectors, and a projection stamp must not
suppress those effects on a later reprocess. Home reads the row-level
provenance together with the debt clock.

Processing acceptance can leave a pending timestamp without a due time.
Keep its valid non-future clock when arming it. Batch-live rows retaining a
finalization id require transactionally verified, generation-bound custody.

A row whose ``created_at`` is already past the repair age gate gets the
provenance but no debt. That is an honest non-debt disposition: the repair
never sees it, so it cannot park it one-way. Home never presents it as
"Writing notes" forever: it keeps the row, which carries the projected
speech, as a finished card unless a summary block makes it noise.

### `projection_owns_finalization(row: Row) -> bool`

A transaction verified this exact finalizer's successful terminal handoff.

### `retryable_finalization_owns(row: Row) -> bool`

A finalization job owns this row's summary debt and the repair pass refuses it.

Repair discovery and redrive skip foreign ownership markers and job rows
without a verified batch-projection handoff. An empty attempt must leave
delivery with that owner.

### `refusal(row: Row) -> str | None`

`@phase_shadow.compare('summary_repair', accepts=lambda result: result is None)`

### `rearm_after_refusal_clear(existing: Row, restored: Row) -> float | None`

Recover the original obligation inside the refusal-removal transaction.

Never restart the deadline at undo time, replace an armed due, or enroll
a row whose original acceptance is unknown or whose restored state refuses.

### `finalization_pending(row: Row, uid: str, job_id: str) -> bool`

The current finalization lease may finish its own completed minimum.

Completed is a lifecycle state, not proof of summary delivery. Never bypass
another generation through the background repair path; the finalizer has
already checked its job/revision/lease before calling this predicate.

### `creation_result(write: Row, uid: str) -> Row | None`

### `retires_title_marker(existing: Row, write: Row) -> bool`

Whether this processing write's notes must delete the stored stand-in's title marker.

``merge_result`` deletes it on such a write: the processing write merges
maps and keeps every leaf it omits, so the stand-in's
``structured.title_provenance`` would outlive the real notes, and Home and
the settling-fragment filter would keep treating the summarized row as a
provisional minimum. A write that states its own marker keeps it.

### `merge_result(existing: Row, write: Row, uid: str, *, now: float | None = None) -> Row | None`

Inside the existing revision-fenced transaction, before its write.

### `lane(row: Row) -> str`

### `emit(receipt: Row | None) -> None`

### `emit_result(uid: str, changed: bool, receipt: Row | None, outcome: str | None, invalidate: Callable[[str], None], persisted: bool = True) -> None`

Preserve post-commit housekeeping and count only committed terminals.

## Internal functions

### `_past_age_gate(created_at: Any, *, now: float) -> bool`

Mirror ``utils.enrichment.age_gate.expired`` for the created-at clock.

Importing ``age_gate`` here would pull its lazy parking import into the
batch worker's static source closure, and that path reaches a testing-only
module the worker image does not ship. The cutoff and config are the same.

### `_refusal(row: Row) -> str | None`

### `_retire_title_marker(existing: Row, write: Row) -> None`

### `_merge_historical(existing: Row, write: Row, current: float) -> None`

A historical row owes no automatic summary; its open-time summary is a delivered one.
