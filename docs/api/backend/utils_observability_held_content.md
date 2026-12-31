# `utils.observability.held_content`

<small>`utils/observability/held_content.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/held_content.py)</small>

Held-content ramp signals. Labels are closed sets and never identify a person.

Counters are armed at import so a quiet process still exports zero. Fleet gauges
stay absent until the redrive scheduler publishes one snapshot. Read each gauge
from the replica whose snapshot timestamp is newest. Do not sum() them, and do
not max() the gauge itself: a previous replica can still export an older value.

When pending holds exist and none has a positive listed_at, oldest age is the
sentinel -1 and omi_held_content_undated_pending_count carries the count. Age 0
is an empty population, or a dated hold listed at the snapshot clock.

**`CAPTURE_KINDS`** = `('lost', 'byte_mismatch', 'frame_mismatch', 'ack_without_authority')`

**`CHOICE_OUTCOMES`** = `('ok', 'stale_period_409', 'no_capability', 'intent_only')`

**`RECOVERY_RESULTS`** = `('attempt', 'completed')`

**`ERASURE_OUTCOMES`** = `('failure', 'post_delete_publication')`

**`PUBLICATION_RETRY_OUTCOMES`** = `('retried_ok', 'exhausted', 'staged_unverified', 'source_orphaned')`

**`PUBLICATION_RETRY_CAUSES`** = `('throttle', 'timeout', 'connection', 'other')`

**`STAGING_RETRY_OUTCOMES`** = `(StagingRetryOutcome.RETRIED_OK, StagingRetryOutcome.DEFERRED, StagingRetryOutcome.EXHAUSTED, StagingRetryOutcome.PERMAN`

**`STAGING_RETRY`** = `Counter('omi_held_content_staging_retry', 'Held upload outcomes: deferred has a durable journal; retained still owns vol`

**`DEFERRED_SECONDS`** = `Counter('omi_held_content_deferred_seconds', 'Held seconds handed to encrypted staging journals')`

**`PCM_CUSTODY_SECONDS`** = `Gauge('omi_held_content_pcm_custody_seconds', 'Process-local pending held PCM seconds')`

**`LIVE_STORAGE_QUOTA_REFUSALS`** = `Counter('omi_held_content_live_storage_quota_refusals', 'Live sessions that hit the monthly held-audio storage quota at `

**`CHOICE_METHODS`** = `('get', 'put')`

**`TRANSITION_TAIL_OUTCOMES`** = `(TransitionTailOutcome.COALESCED, TransitionTailOutcome.SEALED)`

**`TRANSITION_TAIL`** = `Counter('omi_held_content_transition_tail', 'Deferred tiny PCM tails joined by compatible capture or sealed without a ne`

**`CAPTURE`** = `Counter('omi_held_content_capture', 'Held capture exceptions: lost audio, byte or frame mismatch, or an acknowledgement `

**`CHOICE`** = `Counter('omi_held_content_choice', 'Budget-choice route outcomes', ['outcome'])`

**`CHOICE_5XX`** = `Counter('omi_held_content_choice_5xx', 'Budget-choice route server errors')`

**`CHOICE_LATENCY`** = `Histogram('omi_held_content_choice_latency_seconds', 'Budget-choice route latency so p95 can be computed', ['method'], b`

**`UNDATED_OLDEST_AGE_SENTINEL`** = `-1.0`

**`OLDEST_AGE`** = `Gauge('omi_held_content_oldest_age_seconds', 'Age of the oldest dated pending hold in the redrive fleet snapshot. Publis`

**`PENDING_COUNT`** = `Gauge('omi_held_content_pending_count', 'Pending held items in the redrive fleet snapshot. Read the replica whose omi_he`

**`PENDING_SECONDS`** = `Gauge('omi_held_content_pending_seconds', 'Pending held seconds in the redrive fleet snapshot. Read the replica whose om`

**`UNDATED_PENDING`** = `Gauge('omi_held_content_undated_pending_count', 'Pending holds with no positive listed_at in the redrive fleet snapshot.`

**`RECOVERY`** = `Counter('omi_held_content_recovery', 'Held recovery attempts and completions', ['result'])`

**`RECOVERY_SKIPPED`** = `Counter('omi_held_content_recovery_skipped', 'Backlog items a processing choice skipped with no recovery attempt, so rec`

**`BACKLOG_CHOICE_SOURCES`** = `('manual', 'trial', 'conversion')`

**`RELEASE_DECISIONS`** = `('granted', 'kill_switch', 'owner_day', 'legacy_route', 'legacy_started', 'not_idle', 'fleet_budget')`

**`RELEASE`** = `Counter('omi_held_content_backlog_release', 'Automatic release decisions per recording; granted is the only one that spe`

**`BACKLOG_CHOICE`** = `Counter('omi_processing_backlog_choice', 'Processing-backlog choices by source: manual is POST /v1/users/processing-back`

**`PACING_OUTCOMES`** = `('granted', 'deferred', 'refused')`

**`PACING`** = `Counter('omi_held_recovery_pacing_intents', 'Recovery intent budget decisions', ['outcome'])`

**`PACING_AUDIO`** = `Counter('omi_held_recovery_pacing_audio_seconds', 'Audio tokens requested by decision', ['outcome'])`

**`PACING_AGE`** = `Histogram('omi_held_recovery_pacing_deferred_age_seconds', 'Age since first durable pacing deferral, sampled when a held`

**`BACKLOG`** = `Gauge('omi_held_content_backlog_items', 'Processing-backlog items in the redrive fleet snapshot. Read the replica whose `

**`FLEET_SNAPSHOT_TIMESTAMP`** = `Gauge('omi_held_content_fleet_snapshot_timestamp_seconds', 'Unix time of the latest held-content fleet snapshot on this `

**`ERASURE`** = `Counter('omi_held_content_erasure', 'Held erasure failures and post-delete publication', ['outcome'])`

**`PUBLICATION_RETRY`** = `Counter('omi_held_content_publication_retry', 'Live cap publication attempts that retried a transient failure, as a Fire`

**`COHORT_SOURCE`** = `Gauge('omi_held_content_cohort_source', 'Active held-content cohort source', ['source'])`

**`COHORT_PERCENT`** = `Gauge('omi_held_content_cohort_percent', 'Active held-content cohort percent; 0 denies by percent')`

**`COHORT_REFRESH_FAILURES`** = `Counter('omi_held_content_cohort_refresh_failures', 'Held-content cohort refresh failures', ['reason'])`


## Functions

### `record_transition_tail(outcome: str) -> None`

### `record_capture(kind: str) -> None`

### `record_live_storage_quota_refusal() -> None`

### `record_choice(outcome: str) -> None`

### `record_choice_server_error() -> None`

### `finish_choice(method: str, started: float, outcome: str | None) -> None`

### `record_recovery(result: str) -> None`

### `record_recovery_skipped(outcome: str) -> None`

### `record_release(decision: str) -> None`

### `record_backlog_choice(source: str, outcome: str) -> None`

### `record_pacing(outcome: str, seconds: float, deferred_age: float = 0) -> None`

### `record_erasure(outcome: str) -> None`

### `record_publication_retry(outcome: str, cause: str = 'other') -> None`

### `record_staging_retry(outcome: str) -> None`

### `record_deferred_seconds(seconds: float) -> None`

### `publish_fleet(snapshot: dict, *, now: float | None = None) -> None`

Publish one scheduler snapshot.

An empty population clears every fleet gauge, including undated pending, to 0.
When pending holds remain and none has a positive ``listed_at``, oldest age
is ``UNDATED_OLDEST_AGE_SENTINEL`` (-1), never 0. A dated hold listed at or
after ``now`` is a real age of 0.

## Internal functions

### `_inc(counter, **labels) -> None`

### `_gauge_number(value, *, whole: bool) -> float`
