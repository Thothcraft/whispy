# `utils.conversations.pipeline_ledger_metrics`

<small>`utils/conversations/pipeline_ledger_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/pipeline_ledger_metrics.py)</small>

Bounded-label Prometheus gauges for the C2 ledger census.

The census route refreshes these on every successful read. Stage is a bounded
enum; no uid, conversation id, title or content is ever a label. A missing
sample is covered by the sample-stale alert, never a healthy zero.

**`STUCK_STAGES`** = `('capturing', 'sealed', 'transcribed', 'noted')`

**`_STUCK_ROWS`** = `_gauge('omi_pipeline_ledger_stuck_rows', 'Stuck ledger rows by stage.', ('stage',))`

**`_STUCK_USERS`** = `_gauge('omi_pipeline_ledger_stuck_users', 'Distinct owners with stuck rows by stage.', ('stage',))`

**`_OLDEST_STUCK`** = `_gauge('omi_pipeline_ledger_oldest_stuck_age_seconds', 'Oldest stuck row age by stage.', ('stage',))`

**`_NEW_STUCK`** = `_gauge('omi_pipeline_ledger_new_stuck_per_hour', 'Rows that became stuck in the last hour.', ('stage',))`

**`_UNKNOWN_END_SHARE`** = `_gauge('omi_pipeline_ledger_unknown_end_type_share', 'Share of rows with an unknown end type.')`

**`_REFRESHED_AT`** = `_gauge('omi_pipeline_ledger_refreshed_at_seconds', 'Unix time of the last census refresh.')`


## Functions

### `refresh_gauges(result: Mapping[str, Any]) -> None`

Publish the census as bounded-label gauges; never a healthy zero for unknown data.

## Internal functions

### `_gauge(name: str, doc: str, labels: tuple[str, ...] = ()) -> Any`
