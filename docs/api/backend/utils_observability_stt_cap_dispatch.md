# `utils.observability.stt_cap_dispatch`

<small>`utils/observability/stt_cap_dispatch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/stt_cap_dispatch.py)</small>

Additive dispatch provenance, independent of root usage and unit projection.

**`AUDIO_SECONDS`** = `Counter('omi_stt_cap_provider_audio_seconds', 'Provider-accepted or cap-suppressed audio; never the legacy monthly usage`

**`BATCH_ADMISSION_STAGE_SECONDS`** = `Histogram('omi_batch_compute_admission_stage_seconds', 'Admission substage wall time including executor wait; bounded st`

**`CONFIG_ERRORS`** = `Counter('omi_stt_cap_launch_config_errors', 'Invalid subscription launch configuration', ['reason'])`

**`RECONCILIATION`** = `Counter('omi_stt_cap_recovery_reconciliation', 'Held piece reconciliation transitions', ['outcome'])`

**`COHORT_SOURCE`** = `Gauge('omi_stt_cap_cohort_source', 'Active cohort source (one hot)', ['source'])`

**`COHORT_PERCENT`** = `Gauge('omi_stt_cap_cohort_percent', 'Active percentage; explicit UID members are not represented')`

**`COHORT_REFRESH_FAILURES`** = `Counter('omi_stt_cap_cohort_refresh_failures', 'Cohort refresh failures', ['reason'])`

**`RECOVERY_COHORT_NARROWED`** = `Gauge('omi_stt_cap_recovery_cohort_narrowed', 'Recovery-only cohort configuration (one hot)', ['state'])`

**`DISPATCH_DECISIONS`** = `Counter('omi_stt_cap_dispatch_decisions', 'Allowance decisions before offline provider spend; bounded labels, no account`


## class `DispatchPath(StrEnum)`

- **`SYNC_V1`** = `'sync_v1'`
- **`SYNC_V2`** = `'sync_v2'`
- **`SYNC_SEGMENT`** = `'sync_segment'`
- **`LANGUAGE_PROBE`** = `'sync_language_probe'`
- **`EMPTY_RETRY`** = `'sync_empty_retry'`
- **`MULTILINGUAL`** = `'sync_multilingual'`
- **`BATCH_GPU`** = `'batch_gpu'`
- **`BATCH_INTAKE`** = `'batch_intake'`
- **`BATCH_PROVIDER`** = `'batch_provider'`
- **`SPEECH_REDRIVE`** = `'batch_speech_redrive'`
- **`QUARANTINE`** = `'batch_quarantine'`

## class `DispatchReason(StrEnum)`

- **`SCOPE_DISABLED`** = `'scope_disabled'`
- **`CONSENT_DENIED`** = `'consent_denied'`
- **`ALLOWANCE_EXHAUSTED`** = `'allowance_exhausted'`
- **`BUDGET_EXHAUSTED`** = `'budget_exhausted'`
- **`ALLOWANCE_UNAVAILABLE`** = `'allowance_unavailable'`
- **`ACCESS_DENIED`** = `'access_denied'`
- **`ENTITLED`** = `'entitled'`
- **`BYOK`** = `'byok'`

## Functions

### `record_reconciliation(outcome: str, hold_id: str, piece: str) -> None`

### `record_audio(path, outcome, provider, seconds, exhausted = False)`

### `record_decision(path: DispatchPath, allowed: bool, reason: DispatchReason) -> bool`

### `allowance_decision_reason(allowance) -> DispatchReason`

### `record_allowance_decision(path: DispatchPath, allowance) -> bool`
