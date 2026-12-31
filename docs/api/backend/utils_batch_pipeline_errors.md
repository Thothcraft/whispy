# `utils.batch_pipeline.errors`

<small>`utils/batch_pipeline/errors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/errors.py)</small>

Model-free process fencing shared by the worker and lease coordinator.

**`WORKER_VALIDATION_STAGES`** = `reason_values(WorkerValidationStage)`

**`WORKER_VALIDATION_REASONS`** = `reason_values(WorkerValidationReason)`


## class `FatalGpuError(RuntimeError)`

GPU process must restart; never turn this flight into a segment failure.

## Functions

### `error_site_field(error: BaseException) -> str`

Return a static source file and line from an exception, never its payload.

### `validate_worker_failure(failure)`

Durable diagnostics accept closed codes only, never an exception message.
