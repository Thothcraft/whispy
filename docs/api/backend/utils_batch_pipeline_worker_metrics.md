# `utils.batch_pipeline.worker_metrics`

<small>`utils/batch_pipeline/worker_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/worker_metrics.py)</small>

Worker IO telemetry with closed labels and no content or identifiers.

**`ADMISSION`** = `Counter('omi_batch_pipeline_admission_receipts_total', 'Client admission receipts', ['outcome'])`

**`STRICT_VAD`** = `Counter('omi_batch_pipeline_strict_vad_shadow_total', 'CPU-only strict VAD comparison', ['outcome'])`

**`STRICT_CPU`** = `Histogram('omi_batch_pipeline_strict_vad_shadow_cpu_seconds', 'Thread CPU consumed by strict VAD shadow')`

**`COLLECTORS`** = `(ADMISSION, STRICT_VAD, STRICT_CPU)`


## Functions

### `admission(outcome)`

### `strict_vad(silent, nonempty, asr_empty = False)`
