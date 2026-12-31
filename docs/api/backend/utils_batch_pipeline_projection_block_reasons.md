# `utils.batch_pipeline.projection_block_reasons`

<small>`utils/batch_pipeline/projection_block_reasons.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_block_reasons.py)</small>

Bounded reason and producer labels for projection diagnostics.

**`BATCH_PROJECTION_BLOCK_REASONS`** = `frozenset({'intake_binding_mismatch', 'invalid_recording_clock', 'invalid_recording_identity', 'invalid_recording_interv`

**`_SWEEP_BLOCK_MESSAGES`** = `{'privacy disposition requires a source deletion tombstone': 'source_deletion_tombstone_required', 'canonical source res`


## Functions

### `projection_block_reason(error: BaseException) -> str`

Return only the closed, log-safe projection block reason token.

### `sweep_block_reason(error: ProjectionBlocked | BatchPrivacyBlocked) -> str`

### `sweep_block_group(entry: dict | None, reason: str) -> tuple[str, str]`
