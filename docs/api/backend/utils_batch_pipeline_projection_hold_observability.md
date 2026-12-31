# `utils.batch_pipeline.projection_hold_observability`

<small>`utils/batch_pipeline/projection_hold_observability.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_hold_observability.py)</small>

Content-free, post-commit attribution for projection quarantine writes.

**`HOLD_REASONS`** = `frozenset({'ambiguous_generation', 'conflict', 'poison_head', 'payload_contract', 'sibling'})`


## Functions

### `log_projection_hold(reason: HoldReason) -> None`
