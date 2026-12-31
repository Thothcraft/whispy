# `utils.sync.absorption_metrics`

<small>`utils/sync/absorption_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/absorption_metrics.py)</small>

Id-free donor absorption and published-row counters, emitted after commit.

The transaction returns bounded labels from the *pre-redirect* stored donor.
Only its successful result is consumed. Retried intake sees the existing
tombstone, and cleanup/repointing of ancestry never creates another observation.
Like every process-local Prometheus counter, a crash after commit but before
emission/scrape can lose an observation; this is not a durable billing ledger.

**`SOURCE_KINDS`** = `frozenset({'omi', 'phone', 'desktop', 'sdcard', 'other'})`

**`BOOL_LABELS`** = `('true', 'false')`

**`OBSERVATIONS_FIELD`** = `'_sync_absorption_observations'`

**`PUBLISHED_FIELD`** = `'_sync_published_observations'`

**`ABSORBED_TOTAL`** = `Counter('omi_sync_bridge_absorbed_total', 'Committed sync donor absorptions by bounded source kind, intake bridge pendin`

**`PUBLISHED_TOTAL`** = `Counter('omi_sync_published_rows_total', 'Committed created sync rows including size rollovers by bounded source kind an`


## Functions

### `row_labels(row: Mapping[str, Any]) -> tuple[str, str]`

### `donor_labels(row: Mapping[str, Any]) -> tuple[str, str, str]`

Use the metadata-only enrichment fence without changing processing policy.

### `absorption_observations(plans: Iterable[Any]) -> list[tuple[str, str, str]]`

Called after plan encoding; labels are transient and never written.

Count direct donors once across all accepted size-rollover plans, excluding
already redirected tombstones and ancestor redirect repairs.

### `capture_assignment_metrics(conversation: dict, plans: list[Any]) -> None`

Best-effort preparation must never abort the assignment transaction.

Only accepted plans reach this seam, after all persistence payloads have
been encoded. Neither observation field is written to Firestore.

### `record_assignment_metrics(conversation: dict) -> None`

Consume each family once after commit; telemetry must not fail intake.

## Internal functions

### `_prime() -> None`
