# `utils.batch_pipeline.source_reuse`

<small>`utils/batch_pipeline/source_reuse.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/source_reuse.py)</small>

Bounded exact-source counters and live kill switch; no CPU intake imports.

**`EVENTS`** = `Counter('omi_batch_pipeline_source_reuse_total', 'Observed exact-source reuse decisions', ['event'])`

**`SECONDS`** = `Counter('omi_batch_pipeline_source_reuse_seconds_total', 'Observed source input seconds, not GPU wall time', ['event'])`


## Functions

### `observe(event: str, seconds: float = 0.0) -> None`
