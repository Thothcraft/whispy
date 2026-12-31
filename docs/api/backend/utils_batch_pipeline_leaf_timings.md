# `utils.batch_pipeline.leaf_timings`

<small>`utils/batch_pipeline/leaf_timings.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/leaf_timings.py)</small>

Propagate the worker's private timing registry through synchronous leaf calls.

The context is installed inside the actual IO/model thread, never at submission.
Other artifact callers have no active profiler and retain a no-op fast path.

**`STAGES`** = `frozenset({'download', 'download_metadata', 'decrypt', 'decode', 'encrypt', 'upload', 'artifact_register', 'embedding', `


## Functions

### `active(timings: StageTimings | None)`

`@contextmanager`

### `measure(stage: str)`

`@contextmanager`

### `call(stage, function, *args, **kwargs)`

### `embedding_hook(model)`

`@contextmanager`

Time pyannote's existing embedding hook; restore it even on model failure.

The dedicated chain already serializes model calls. No model precision,
CUDA synchronization, input, clustering or result is changed.
