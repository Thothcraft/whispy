# `utils.batch_pipeline.correctness_metrics`

<small>`utils/batch_pipeline/correctness_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/correctness_metrics.py)</small>

Observed committed transitions, never a database reconciliation or scan.

Counters are process-local and can undercount a lost transaction reply or process
exit. Sum rates/increases across CPU and GPU processes; never equate a sampled
counter delta with a durable ledger census. Labels contain only closed tokens.

`failed` counts every quarantine (CUDA, validation, empty ASR) and `recovered`
automatic recoveries with a result (epoch-2 operator successes are not counted),
so failed/admitted is not an unrecovered-empty-ASR rate.
Gate a ramp on durable job fields (`recovery_state`, `worker_empty_evidence`).

**`TRANSITIONS`** = `Counter('omi_batch_pipeline_correctness_transitions_total', 'Observed committed transitions', ['event', 'source'])`

**`DURATION`** = `Counter('omi_batch_pipeline_correctness_audio_seconds_total', 'Captured duration at each observed transition', ['event']`

**`LABELS`** = `Counter('omi_batch_pipeline_projected_segments_total', 'New persisted segments by assignment authority', ['authority'])`

**`CONFLICT_HOLDS`** = `Counter('omi_batch_pipeline_projection_conflict_holds_total', 'Observed assignment conflict holds', ['subtype'])`


## Functions

### `record_conflict_hold(subtype: object) -> None`

### `enabled() -> bool`

### `record(event: str, *, source: str = 'cpu', seconds: float = 0) -> None`

### `record_labels(segments) -> None`
