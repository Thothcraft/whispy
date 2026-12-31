# `utils.batch_pipeline.shadow_recovery`

<small>`utils/batch_pipeline/shadow_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/shadow_recovery.py)</small>

Paid recovery with discarded projection, never customer writes or transcript IO.

## Functions

### `guarded_recovery(repository, segment, item, job, audio, duration, spans, stt, second_stt, ready)`

Mirror the serving disposition without writing content or user accounting.

### `recover(repository, artifacts, segment, *, stt = None, second_stt = None, inspect = inspect_audio)`

Synchronous synthetic/operator adapter; serving uses the async coordinator.

### `async recover_async(repository, artifacts, segment, *, stt = None, second_stt = None, inspect = inspect_audio)`

## Internal functions

### `_recover_steps(repository, artifacts, segment, *, stt = None, second_stt = None, inspect = inspect_audio)`
