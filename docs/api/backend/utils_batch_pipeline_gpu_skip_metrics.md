# `utils.batch_pipeline.gpu_skip_metrics`

<small>`utils/batch_pipeline/gpu_skip_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/gpu_skip_metrics.py)</small>

Process-local Prometheus counters for batch diarization skip decisions.

Labels are closed tokens only; never segment IDs, owners or clocks. Sum across
worker processes. ``decision`` is one of DECISIONS, ``outcome`` one of
UNIT_OUTCOMES, ``speakers`` one of SPEAKER_TOKENS and ``flight`` one of
FLIGHT_TOKENS.

**`DECISIONS`** = `frozenset({'full_flag_off', 'full_kept_over_80pct', 'full_no_evidence', 'full_compaction_error', 'full_compacted_empty',`

**`DIARIZATION_DECISIONS`** = `Counter('omi_batch_pipeline_diarization_decisions_total', 'Batch worker diarization decisions per unit', ['decision'])`

**`DIARIZATION_AUDIO_SECONDS`** = `Counter('omi_batch_pipeline_diarization_audio_seconds_total', 'Batch unit audio seconds and seconds actually sent to the`

**`UNIT_OUTCOMES`** = `frozenset({'silence', 'skipped_single', 'diarized'})`

**`SPEAKER_TOKENS`** = `frozenset({'0', '1', '2', '3', '4', '5', '6_plus'})`

**`FLIGHT_TOKENS`** = `frozenset({'off', 'on'})`

**`UNIT_OUTCOME`** = `Counter('omi_batch_pipeline_unit_diarization_outcome_total', 'Units reaching persistence assembly by final diarization o`

**`UNIT_SPEAKERS`** = `Counter('omi_batch_pipeline_unit_speakers_total', 'Units reaching persistence assembly by distinct diarized speaker coun`

**`UNIT_TURNS`** = `Histogram('omi_batch_pipeline_unit_speaker_turns', 'Speaker turns per unit reaching persistence assembly', ['flight'], b`

**`COMPACTED_UNASSIGNED_UNITS`** = `Counter('omi_batch_pipeline_compacted_unassigned_units_total', 'Persisted speech-only diarization results with at least `

**`COMPACTED_UNASSIGNED_WORDS`** = `Counter('omi_batch_pipeline_compacted_unassigned_words_total', 'Words outside every turn in persisted speech-only diariz`

**`WORKER_COUNTERS`** = `(DIARIZATION_DECISIONS, DIARIZATION_AUDIO_SECONDS, COMPACTED_UNASSIGNED_UNITS, COMPACTED_UNASSIGNED_WORDS, UNIT_OUTCOME,`


## Functions

### `register_on(registry) -> None`

Also expose this module's collectors on an explicit registry.

The dedicated worker serves /metrics from the CollectorRegistry built in
diarizer.batch_pipeline_runtime, not the prometheus_client default, so
default-registered counters are invisible from worker pods unless they are
registered here too (the historical omi_batch_pipeline_diarization_decisions
gap and the FP32-parity unit families).

### `record_decision(decision: str, *, unit_seconds: float = 0.0, diarized_seconds: float = 0.0) -> None`

### `record_compacted_unassigned(words: int) -> None`

### `record_unit_diarization(outcome: str, turns: Any, *, flight_batching: bool) -> None`

Count-only per-unit diarization shape, for FP32 flight-batching parity gates.

Units are counted at persistence assembly, not at durable commit. Labels
carry speaker-count buckets and the worker's flight-batching mode only;
no segment IDs, owners, words, clocks or audio.
