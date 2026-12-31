# `utils.observability.firestore_probe_export`

<small>`utils/observability/firestore_probe_export.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/firestore_probe_export.py)</small>

Export existing in-process counters; never construct a client or issue a read.

**`COLLECTORS`** = `(FIRESTORE_BILLED_READS, FIRESTORE_BILLED_READS_BY_CALLER, lease_metrics.EXPIRED_WOULD, lease_metrics.EXPIRED_SEALED, le`

**`COUNTER_SAMPLES`** = `{'omi_record_token_lease_expired_would_total': (lease_metrics.EXPIRED_WOULD, ()), 'omi_record_token_lease_expired_sealed`

**`CHILD_FD_ENV`** = `'OMI_FIRESTORE_PROBE_TERMINAL_FD'`

**`MAX_TERMINAL_BYTES`** = `4 * 1024 * 1024`

**`REPAIR_OLDEST`** = `Gauge('omi_record_seal_oldest_age_seconds', 'Oldest unsealed finish age in the repair discovery sample', registry=None)`

**`REPAIR_RUN_OUTCOMES`** = `Counter('omi_record_seal_repair_run_outcomes_total', 'Terminal repair coordinator runs by outcome and stopping phase; us`

**`REPAIR_RUN_PHASES`** = `reason_values(RecordSealRepairRunStage)`

**`REPAIR_RUN_OUTCOME_VALUES`** = `reason_values(RecordSealRepairRunOutcome)`


## Functions

### `record_repair_run_outcome(outcome, phase)`

### `register_probe_collectors(registry, *, repair_age = False)`

### `repair_probe_server(*, port = 9090, addr = '0.0.0.0')`

`@contextmanager`

Scrape the active CronJob's aggregate sample and folded child counters.

### `terminal_totals()`

### `terminal_probe_totals(service = None, *, fd = None, log_empty = True)`

`@contextmanager`

Finally runs on success/error/SIGTERM unwind; SIGKILL cannot be counted.

### `launch_with_probe(factory, *args, **kwargs)`

Give a disposable child an aggregate-only fd, separate from row IPC.

### `collect_child_probe(process)`

Fold terminal child reads into the parent's served counters at reap.

## Internal functions

### `_emit(payload, level = logging.INFO)`

### `_unavailable()`
