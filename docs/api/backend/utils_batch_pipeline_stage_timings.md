# `utils.batch_pipeline.stage_timings`

<small>`utils/batch_pipeline/stage_timings.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/stage_timings.py)</small>

Content-free wall timings for the dedicated worker's serialized chain.

**`STAGES`** = `frozenset({'pump_cycle', 'maintenance', 'pull', 'admission', 'worker_flight', 'worker_flight_deep', 'publication', 'rene`


## class `StageTimings`

Per-stage wall-clock histogram; a disabled or unwired instance is a no-op.

``BATCH_PIPELINE_STAGE_PROFILING_ENABLED`` gates histogram creation once at
construction (see ``config.batch_pipeline.stage_profiling_enabled``); the
dedicated runtime passes its explicit ``CollectorRegistry`` so samples are
exposed only on the worker's own ``/metrics`` endpoint.

### `__init__(self, registry: CollectorRegistry | None = None)`

### `call(self, stage, function, *args, **kwargs)`

### `measure(self, stage: str)`

`@contextmanager`
