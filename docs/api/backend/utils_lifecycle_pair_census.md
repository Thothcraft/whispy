# `utils.lifecycle_pair_census`

<small>`utils/lifecycle_pair_census.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/lifecycle_pair_census.py)</small>

Leader-fenced, cursor-based lifecycle pair observations (402 reads/pass).

No repair and no log text. Three indexed passes rotate through active jobs,
queued mirrors and processing conversations. Metrics describe a bounded page,
not the fleet's exact mismatch stock.

**`KINDS`** = `('conv_queued_job_terminal', 'conv_processing_job_terminal', 'job_live_conv_missing', 'finalization_job_id_set_job_absen`

**`PAGE_SIZE`** = `200`

**`CADENCE_SECONDS`** = `300`

**`LIVE`** = `frozenset({'queued', 'leased', 'blocked_byok'})`

**`TERMINAL`** = `frozenset({'completed', 'dead_letter'})`

**`PHASES`** = `('jobs', 'queued', 'processing')`

**`JOB_FIELDS`** = `('status', 'kind', 'uid', 'conversation_id', 'finalization_revision', 'created_at')`

**`CONV_FIELDS`** = `('status', 'finalization_status', 'finalization_job_id', 'finalization_revision', 'deleted', 'is_deleted', 'discarded', `

**`MISMATCH`** = `Gauge('omi_finalization_pair_mismatch', 'Pair mismatches in each leg last bounded page, not fleet stock', ['leg', 'kind'`

**`NEW_MISMATCH`** = `Gauge('omi_finalization_pair_new_mismatch', 'Recent-job pair mismatches in each leg last bounded page', ['leg', 'kind'])`

**`OBSERVED`** = `Gauge('omi_finalization_pair_observed_at_seconds', 'Last successful fenced observation of this indexed leg', ['leg'])`

**`TRUNCATED`** = `Gauge('omi_finalization_pair_scan_truncated', '1 when this indexed leg has another page or an uninspectable row', ['leg'`

**`_LOCK`** = `threading.Lock()`


## Functions

### `classify(job, conversation, job_id)`

### `sample(client, state, *, now = None)`

### `run_page(client, now, token)`

### `observe(*, client = None, now = None)`

## Internal functions

### `_part(value)`
