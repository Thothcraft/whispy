# `utils.batch_pipeline.result_protocol`

<small>`utils/batch_pipeline/result_protocol.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/result_protocol.py)</small>

Result metadata contract across independently deployed intake and mergers.

Only markers recoverable from the immutable job belong here. A merger copies
metadata, not source semantics; a pre-registry merger can omit the copy without
blocking projection. Unknown requirements must stay out of the ordered log.

**`SOURCE_MARKERS`** = `{'source_reuse_version': 1, 'source_alias_version': 1}`

**`REQUIRED`** = `'required_result_markers'`

**`REFUSED`** = `Counter('omi_batch_result_protocol_refused_total', 'Merge transaction attempts refusing unknown requirements')`


## Functions

### `stamp(job: dict, marker: str) -> None`

Attach a registered, job-authoritative requirement; never upgrade a version by accident.

### `requirements(job: dict)`

Interpret registered requirements preserved by older job mutators.

Older projectors can convert an accepted alias to own-audio work while
leaving a stale alias requirement behind. The suspended log slot witnesses
the exact registered alias-to-reuse transition.

### `supported(job: dict) -> bool`

Legacy jobs and witnessed fallback transitions retain their registered requirements.

### `merge_markers(job: dict) -> dict | None`

None means delay without consuming the job, predecessor edge, or log sequence.

The counter counts transaction attempts, including retries. No fleet inventory
is inferred from successful output by a single worker.

## Internal functions

### `_witnesses_own_audio_fallback(job: dict, fallback: dict, slot: dict) -> bool`

Match the preserved log position and original result to the same job.
