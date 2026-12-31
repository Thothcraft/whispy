# `utils.batch_pipeline.contracts`

<small>`utils/batch_pipeline/contracts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/contracts.py)</small>

GPU-independent batch protocol. No provider imports or import-time IO.

**`MAX_PROJECTION_PARTS`** = `128`

**`VAD_EOF_OVERRUN_SECONDS`** = `0.1 + 1 / 16000`

**`WORK_OUTCOMES`** = `reason_values(WorkOutcome)`

**`EMPTY_WORKER_REASONS`** = `frozenset({WorkerValidationReason.EMPTY_ASR.value, WorkerValidationReason.NO_OWNED_WORDS.value})`

**`HEARTBEAT_SECONDS`** = `20.0`

**`INTAKE_CONTEXT_CHUNK`** = `b'OMIM'`

**`INTAKE_CONTEXT_VERSION`** = `1`

**`INTAKE_CONTEXT_LIMIT`** = `65536`


## class `WorkItem`

Decorators: `dataclass(frozen=True)`

- **`segment_id`** = `str`
- **`owner_id`** = `str`
- **`capture_at`** = `float`
- **`audio_uri`** = `str`
- **`duration_seconds`** = `float`
- **`priority`** = `Priority`
- **`unit_kind`** = `str`
- **`conversation_id`** = `str | None`
- **`privacy_generation`** = `int | None`
- **`requires_compute_admission`** = `bool`
- **`shadow`** = `bool`
- **`timing_store`** = `str | None`
- **`language_receipt_enabled`** = `bool | None`
- **`capture_time_trust`** = `str | None`
- **`capture_source_conversation_id`** = `str | None`
- **`source_reuse_key`** = `str | None`
- **`source_alias_of`** = `str | None`
- **`source_conversation_ids`** = `tuple[str, ...]`

### `from_dict(cls, value: dict) -> 'WorkItem'`

`@classmethod`

Read a stored item envelope, ignoring fields a newer writer added (reader-first rollout).

### `to_dict(self, *, include_nulls: bool = False)`

Preserve old envelope nulls on request; trust is absent unless explicitly set.

### `__post_init__(self)`

## class `LeasedWork`

Decorators: `dataclass(frozen=True)`

- **`item`** = `WorkItem`
- **`token`** = `str`
- **`attempt`** = `int`
- **`lease_until`** = `float`

## class `WorkResult`

Decorators: `dataclass(frozen=True)`

- **`segment_id`** = `str`
- **`result_uri`** = `str`
- **`outcome`** = `str`
- **`language_receipt`** = `dict | None`
- **`worker_image_digest`** = `str | None`

### `__post_init__(self)`

### `to_dict(self)`

### `matches_persisted(self, value)`

Compare core results while tolerating an absent optional rolling-deploy receipt.

## class `HeldWork`

Decorators: `dataclass(frozen=True)`

- **`segment_id`** = `str`
- **`retry_after`** = `int`
- **`reason`** = `str`

## class `FailedWork`

Ordinary retryable worker failure, carrying available VAD evidence.

Decorators: `dataclass(frozen=True)`

- **`segment_id`** = `str`
- **`measured_held_vad_speech_seconds`** = `float | None`
- **`worker_vad_receipt`** = `dict | None`

### `__post_init__(self)`

## class `RecoveryWork`

Non-success handoff after speech VAD and an exhausted or skipped padded ASR retry.

Decorators: `dataclass(frozen=True)`

- **`segment_id`** = `str`
- **`padded_retry_empty`** = `bool`
- **`padded_retry`** = `str | None`
- **`reason`** = `str`
- **`measured_held_vad_speech_seconds`** = `float | None`
- **`worker_vad_receipt`** = `dict | None`

### `__post_init__(self)`

## class `ValidationFailureWork`

Terminal for this GPU chain, retained for independent fenced recovery.

Decorators: `dataclass(frozen=True)`

- **`segment_id`** = `str`
- **`stage`** = `str`
- **`reason`** = `str`
- **`measured_held_vad_speech_seconds`** = `float | None`
- **`worker_vad_receipt`** = `dict | None`

### `__post_init__(self)`

## class `BatchWorker(Protocol)`

### `process_batch(self, items: Sequence[WorkItem], **kwargs) -> Sequence[WorkResult | HeldWork | FailedWork | RecoveryWork | ValidationFailureWork]`

## class `ProjectionBinding`

Immutable intake metadata; never inferred from a GPU result body.

Stored as ``jobs[segment_id].projection_binding``. Every sibling names the
same bounded complete ``segment_ids`` set. Result-log entries additionally
carry ``previous_segment_id`` (null at the start of an owner log), so
projection preserves the committed log order under concurrent pumps. Log
order is capture order except where the bounded merge head wait or a late
capture appends an earlier capture at the tail (``late_capture``).

Decorators: `dataclass(frozen=True)`

- **`owner_id`** = `str`
- **`job_id`** = `str`
- **`content_id`** = `str`
- **`segment_ids`** = `tuple[str, ...]`
- **`source`** = `str`
- **`client_device_id`** = `str | None`
- **`client_platform`** = `str | None`
- **`is_locked`** = `bool`
- **`private_cloud_sync_enabled`** = `bool`
- **`data_protection_level`** = `str`
- **`target_conversation_id`** = `str | None`
- **`run_token`** = `str | None`
- **`run_epoch`** = `int | None`
- **`privacy_generation`** = `int`
- **`language`** = `str | None`
- **`record_origin`** = `bool`
- **`native_record`** = `bool`
- **`partial_record`** = `bool`

### `__post_init__(self)`

## class `WorkerQueue(Protocol)`

### `pull(self, now: float, limit: int = 1, *, capacity: PoolCapacity | None = None) -> list[LeasedWork]`

### `heartbeat(self, segment_id: str, token: str, now: float) -> bool`

### `complete(self, result: WorkResult, token: str, now: float) -> bool`

### `fail(self, segment_id: str, token: str, now: float) -> bool`

### `recover(self, now: float, limit: int = 100) -> int`

## Functions

### `projection_speech_spans(payload: dict, duration: float) -> list[dict[str, float]]`

Encrypted result contract: original sample-rounded, unpadded VAD union.

No transcript-derived estimate may substitute for this production evidence.
``worker_vad_word_spans`` only positions a bound worker VAD measure at word
clocks; its total is that acoustic measure, never the ASR duration.
Parts/receipts stay embedded in the original result document for erasure.
An EOF span that overruns ``duration`` within the decode tolerance is
clamped to it; ``speech_seconds`` counts the decoded-clock union, so the
accounting check compares the pre-clamp total.

### `validate_measured_vad(seconds, duration = None)`

None is unavailable evidence, never a measured zero.

### `held_vad_census(job, seconds = None)`

Held speech is cumulative evidence: a later lower estimate cannot erase it.

### `held_silence_allowed(job, seconds = None, *, independent = False)`

Every route respects prior speech; guarded subframes need independent proof.

### `held_result_allowed(job, outcome, seconds = None, *, independent = False)`

### `vad_receipt(audio_uri, captured_samples, speech_seconds)`

### `bound_vad_receipt(job, receipt)`

A measured receipt bound to this job's immutable audio input.

### `worker_vad_speech(job)`

Independent GPU VAD speech (seconds) of at least one full frame, else None.

### `worker_vad_word_spans(words, duration, seconds)`

Place the worker's acoustic speech measure at validated word clocks.

Only for strict CPU VAD with no spans under a bound worker VAD receipt. Word
clocks license placement only: the spans always total the acoustic measure
(capped at the captured audio), never the ASR word duration, so settlement,
usage and ramp accounting stay acoustic. Point words carry no voice evidence.

### `attach_held_vad(job, seconds = None, receipt = None, *, receipt_field = 'worker_vad_receipt')`

Validate immutable input binding before a fenced job mutation.
