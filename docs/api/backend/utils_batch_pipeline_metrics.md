# `utils.batch_pipeline.metrics`

<small>`utils/batch_pipeline/metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/metrics.py)</small>

Queue-age autoscaling export. Refresh from a supervised worker, never import IO.

**`PROJECTION_FINISH_READS`** = `Counter('omi_batch_projection_finish_reads_total', 'Finish-page rows read by the projection sweep')`

**`PROJECTION_FINISH_COMPLETED`** = `Counter('omi_batch_projection_finish_completed_total', 'Finish-page rows completed by the projection sweep')`

**`PROJECTION_FINISH_CLASSIFIED`** = `Counter('omi_batch_projection_finish_classified_total', 'Legacy async finish clocks successfully classified by the sweep`

**`PROJECTION_FINISH_CLASSIFICATION_FAILURES`** = `Counter('omi_batch_projection_finish_classification_failures_total', 'Legacy async finish clock classification attempts `

**`PROJECTION_DRAIN_CLAIM_HELD`** = `Counter('omi_batch_projection_drains_skipped_total', 'Owner drain admissions deferred because the fleet claim is held')`

**`PROJECTION_DRAIN_CLAIM_BUSY_BACKOFFS`** = `Counter('omi_batch_projection_claim_busy_backoffs_total', 'Owner drain turns deferred after losing the fleet claim race'`

**`PROJECTION_DRAIN_PRIVACY_STOPS`** = `Counter('omi_batch_projection_privacy_blocked_stops_total', 'Owner drain turns stopped by privacy, with bounded reasons'`

**`PROJECTION_DRAIN_PRIVACY_BACKOFFS`** = `Counter('omi_batch_projection_privacy_backoffs_total', 'Zero-progress privacy owner drain backoffs applied')`

**`PROJECTION_DRAIN_LIVE_TARGET_BACKOFFS`** = `Counter('omi_batch_projection_live_target_backoffs_total', 'Zero-progress awaiting-live-target owner drain backoffs appl`

**`PROJECTION_DRAIN_PRIVACY_ROW_CHANGED`** = `Counter('omi_batch_projection_privacy_row_changed_total', 'Early owner re-requests after a blocked head row changes')`

**`PROJECTION_PRIVACY_RESUMES_ATTEMPTED`** = `Counter('omi_batch_projection_privacy_resumes_attempted_total', 'Fenced privacy refusal replays attempted')`

**`PROJECTION_PRIVACY_RESUMES_SUCCEEDED`** = `Counter('omi_batch_projection_privacy_resumes_succeeded_total', 'Fenced privacy refusal replays completed')`

**`PROJECTION_PRIVACY_FALLTHROUGHS`** = `Counter('omi_batch_projection_privacy_fallthroughs_total', 'Stale privacy refusals retried without a stored refusal')`

**`PROJECTION_PRIVACY_STILL_REFUSED`** = `Counter('omi_batch_projection_privacy_still_refused_total', 'Applicable privacy refusals held, including unchanged holds`

**`RECORD_SEAL_ORPHAN_PARKED`** = `Counter('omi_record_seal_orphan_parked_total', 'Seal passes observing a parked restore obligation on a discarded row', [`

**`VENDOR_HELD_REFRESH_SECONDS`** = `300.0`

**`LABELS`** = `{Priority.FRESH: 'fresh', Priority.RECENT: 'recent', Priority.DEEP: 'deep'}`

**`AGE_TARGETS`** = `{Priority.FRESH: 30, Priority.RECENT: 300, Priority.DEEP: 3600}`

**`PARK_REASONS`** = `frozenset({'privacy', 'pool_duration', 'pool_unit_kind', 'shared_live_policy'})`

**`QUEUE_SAMPLE_FRESH_SECONDS`** = `60.0`


## class `_FreshQueueGauge(Gauge)` *(internal)*

Expire fleet samples at collection even if their supervised refresh stops.

### `__init__(self, *args, fresh = None, **kwargs)`

### `collect(self)`

## class `QueueMetrics`

### `__init__(self, registry: CollectorRegistry = REGISTRY, *, worker_release: str = 'unscoped', namespace: str = 'unscoped', capacity_sampling: bool = False, min_refresh_seconds: float = 0.0, oldest_leader = None, timeliness_leader = None, oldest_min_refresh_seconds: float = 0.0)`

### `record_service(self, service: str, *, age: float | None = None) -> None`

### `record_discovery(self, phase: str, reads: int) -> None`

### `record_head(self, event: str, priority: Priority, *, age: float | None = None) -> None`

### `refresh(self, store: Store, now: float) -> None`

### `refresh_timeliness(self, store: FirestoreStore, now: float) -> None`

One fleet sample per interval; errors preserve the last successful timestamp.

### `refresh_projection(self, store: FirestoreStore, now: float) -> None`

### `record(self, event: str, *, wait_seconds: float | None = None, relet: bool = False, reason: str | None = None) -> None`

### `record_completed_audio(self, outcome: str, seconds: float) -> None`

**Internal methods**

### `_sample_fresh(self, observed: float | None) -> bool`

### `_forget_queue_sample(self) -> None`

### `_refresh(self, store: Store, now: float) -> None`

### `_refresh_queue(self, store: Store, now: float) -> None`

### `_refresh_vendor_held(self, store: Store, now: float) -> None`

Feed ``vendor_route_metrics.held_units``, which had no producer: the gauges read 0 over a real stock.

Runs on the queue sampler's (leader-elected) path, at most every VENDOR_HELD_REFRESH_SECONDS.
A failed read keeps the last values; it never publishes a synthetic zero.

### `_provider_fresh(self) -> bool`

### `_timeliness_sample_visible(self) -> bool`

### `_refresh_timeliness(self, store: FirestoreStore, now: float) -> None`

### `_refresh_all_time(self, store: FirestoreStore) -> None`

## Functions

### `record_privacy_stop(stop: str) -> None`

### `age_seconds(started: float | None, now: float) -> float`
