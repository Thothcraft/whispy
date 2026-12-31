# `utils.other.audio_outbox_metrics`

<small>`utils/other/audio_outbox_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_outbox_metrics.py)</small>

Low-cardinality audio custody signals shared by listen and pusher.

**`CUSTODY_COMMITS`** = `Counter('omi_audio_custody_commits_total', 'Immutable media and manifest receipts committed')`

**`CUSTODY_FAILURES`** = `Counter('omi_audio_custody_failures_total', 'Audio custody failures; producer remains unacknowledged', ['stage', 'reason`

**`WOULD_DROP`** = `Counter('omi_audio_custody_would_drop_total', 'Prevented pre-durability audio drops', ['stage'])`

**`BACKPRESSURE`** = `Counter('omi_audio_custody_backpressure_total', 'Producer waits for custody capacity', ['stage'])`

**`LAST_RISK`** = `Gauge('omi_audio_custody_last_risk_timestamp_seconds', 'Latest custody refusal/failure, including before first scrape')`

**`CUSTODY_FAILURE_REASONS`** = `frozenset({'other', 'conflict', 'transient', 'invalid_argument'})`


## Functions

### `bounded_custody_failure_reason(reason: str) -> str`

### `record_would_drop(stage: str) -> None`

### `record_failure(stage: str, reason: str = 'other') -> None`
