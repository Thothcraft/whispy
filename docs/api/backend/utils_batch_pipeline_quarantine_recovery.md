# `utils.batch_pipeline.quarantine_recovery`

<small>`utils/batch_pipeline/quarantine_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/quarantine_recovery.py)</small>

Fenced legacy recovery with bounded independent recognition for language guards.

**`REWAKE_AFTER_HELD_SECONDS`** = `120`

**`MAX_WAKE_PROBE_ERRORS`** = `3`

**`SECOND_PROVIDER`** = `HELD_RECOVERY_SECOND_PROVIDER`

**`SECOND_PROVIDER_CALLS`** = `Counter('omi_batch_recovery_second_provider_total', 'Second multilingual recovery calls after an empty or failed Modulat`


## class `QuarantineRecovery`

### `__init__(self, store, artifacts, *, stt = transcribe, second_stt = second_transcribe, clock = time.time)`

### `recover(self, segment_id, owner_id)`

Synchronous operator/test entrypoint; serving uses recover_async.

### `async recover_async(self, segment_id, owner_id)`

### `dispatch(self, segment_id, owner_id)`

### `delivered(self, segment_id, outcome, task_name = None)`

A delivery of wake ``-w<seq>`` that left the intent prepared re-arms the
120s cadence for that wake only. Legacy or unnamed deliveries change nothing.

### `sweep(self)`

**Internal methods**

### `_refreshed(self, segment_id, owner_id, job, policy)`

A disabled snapshot with no paid intent follows today's recovery setting.

### `_second_eligible(self, job, empty)`

### `_second_multilingual(self, item, owner_id, audio, empty, policy, *, guarded = False, token = None, first_empty = True, job = None)`

At most one independent call inside the running intent; None leaves custody held.

### `_previous_result(self, job, item, token)`

Adopt a predecessor upload that finished after its missing-object probe.

### `_fetch_recovery_audio(self, segment_id: str, token: str, item: WorkItem) -> tuple[bytes, str | None]`

### `_recover_steps(self, segment_id, owner_id)`

### `_dispatch(self, segment_id, owner_id)`

### `_sweep(self)`

## Functions

### `log_failure(failure)`

### `log_terminal_empty()`

### `metered(record, *args)`

### `record_accepted(owner_id, provider, seconds)`

### `second_provider_eligible(job, empty)`
