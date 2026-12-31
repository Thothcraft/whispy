# `utils.sync.worker_privacy_metrics`

<small>`utils/sync/worker_privacy_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/worker_privacy_metrics.py)</small>

Retain privacy counters across isolated job exits, including SIGKILL.

The child selects Prometheus mmap values before its first import. Only one
child runs at a time. The supervisor scrapes its live counters and folds the
final snapshot after reaping the entire process group, then removes its owned
temporary directory. Storage is bounded by metric cardinality, not job count.

**`COUNTERS`** = `frozenset({'privacy_checks', 'privacy_check_calls', 'privacy_check_reads', 'privacy_conversations_walked', 'privacy_deci`

**`RUNTIME_GAUGES`** = `frozenset({'omi_runtime_percent', 'omi_runtime_percent_source', 'omi_runtime_percent_read_error_seconds', 'privacy_ttl_c`


## class `WorkerPrivacyMetrics(Collector)`

### `__init__(self)`

### `begin_job(self) -> dict[str, str]`

### `finish_job(self) -> None`

### `collect(self) -> Iterator[Metric]`

### `render(self) -> bytes`

**Internal methods**

### `_live_metrics(self) -> list[Metric]`

### `_snapshot(self, live: list[Metric]) -> dict[MetricKey, float]`
