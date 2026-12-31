# `utils.batch_pipeline.projection_walk_stop`

<small>`utils/batch_pipeline/projection_walk_stop.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_walk_stop.py)</small>

Closed, log-safe tokens naming why an owner-chain walk stopped (log only).

**`WALK_STOPS`** = `frozenset({'end', 'deadline', 'limit', 'claim_busy', 'watermark_error', 'read_error', 'prefetch_wait', 'step_deadline', `

**`_BLOCK_MESSAGE`** = `re.compile('[a-z][a-z -]{0,63}')`


## Functions

### `walk_head_stop(error: BaseException) -> str`

Name a bound head whose existing failure resolver left it waiting.

### `walk_block_stop(error: BaseException, reason: str) -> str`

``blocked_<token>``: the closed block reason, else a slug of a constant literal message.
