# `utils.conversations.final_pass_batch`

<small>`utils/conversations/final_pass_batch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/final_pass_batch.py)</small>

Batch final pass on each unit's staged PCM and admitted capture clock.

After successful revalidation, retained private recurring profiles may be published.
Only batch-backed positive-duration segments are candidates for relabeling.

**`_SLOTS`** = `threading.BoundedSemaphore(1)`

**`MAX_AUDIO_SECONDS`** = `7200`

**`MAX_UNITS`** = `MAX_AUDIO_SECONDS // 15`

**`_RECORD_TERMINAL`** = `ContextVar('batch_final_pass_terminal', default=True)`

**`_IDENTITY_ONLY`** = `ContextVar('batch_final_pass_identity_only', default=False)`

**`UNIT_SKIPS`** = `Counter('omi_transcription_final_pass_unit_skips_total', 'Units omitted by whole-pass shared-unit abstention', ['reason'`

**`_RESERVE`** = `"\nfor i = 1, 2 do\n  local spent = tonumber(redis.call('hget', KEYS[i], 'audio_ms') or '0')\n  if spent + tonumber(ARGV`


## class `FinalPassResult(TypedDict)`

- **`outcome`** = `Required[str]`
- **`reason`** = `str`
- **`exception_type`** = `str`
- **`location`** = `str`
- **`failing_unit`** = `str | None`
- **`coverage`** = `dict[str, int]`
- **`coverage_reasons`** = `dict[str, int]`
- **`changed_segments`** = `int`
- **`speaker_count`** = `int`
- **`covered_segments`** = `int`

## class `IncompleteCoverage(ValueError)`

## class `UnitFailureContext`

Decorators: `dataclass`

- **`unit`** = `str | None`

## class `UnitStream`

Decorators: `dataclass`

- **`origin`** = `float`
- **`capacity`** = `int`
- **`units`** = `Iterator[tuple]`
- **`read_budget`** = `ArtifactReadBudget`

## Functions

### `terminal_metrics(enabled)`

`@contextmanager`

### `identity_only_attempt()`

`@contextmanager`

### `count_terminal(outcome)`

### `record_final_pass_failure(outcome: str, **details) -> FinalPassResult`

### `read_unit_references(store, uid, conversation, units, read_budget, diagnostics, failure_context: UnitFailureContext)`

### `decode_unit_evidence(uid, conversation, references, store, artifacts, read_budget, deadline, diagnostics, failure_context: UnitFailureContext, *, identity_turns = None)`

### `run_batch_final_pass(uid, conversation, receipt, *, load_prints, apply, requeue) -> FinalPassResult`

One terminal metric per invocation that runs or fails custody, never per segment.

Non-cohort calls and durable deferrals are outside that contract. A
deferral records fallback telemetry; its later admitted retry owns the result.

## Internal functions

### `_reserve_budget(seconds)`

### `_assemble(stream)`

### `_units(uid, conversation, read_budget, *, deadline, diagnostics = None, failure_context: UnitFailureContext | None = None)`

### `_defer(uid, conversation, requeue, outcome: str, **details) -> FinalPassResult`

### `_run(uid, conversation, receipt, load_prints, apply, failure_context: UnitFailureContext) -> FinalPassResult`
