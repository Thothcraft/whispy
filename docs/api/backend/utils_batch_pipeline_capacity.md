# `utils.batch_pipeline.capacity`

<small>`utils/batch_pipeline/capacity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/capacity.py)</small>

Fail-closed low-priority admission from an explicitly sampled GPU pool budget.

Snapshot slots are supplied by the pool's exclusive worker/admission owner, after
reserving live traffic. This module does not infer slack from time of day or CPU.

**`FRAME_SECONDS`** = `1 / 16000`


## class `PoolCapacity`

Decorators: `dataclass(frozen=True)`

- **`observed_at`** = `float`
- **`available_slots`** = `int`
- **`reserved_fresh_slots`** = `int`
- **`shared_with_live`** = `bool`
- **`live_queue_age_seconds`** = `float`
- **`gpu_utilization`** = `float`
- **`memory_headroom_bytes`** = `int`
- **`max_item_seconds`** = `float`
- **`gpu_id`** = `str | None`

### `limits(self, now: float, *, shared_live_enabled: bool) -> tuple[int, bool, float]`

## Functions

### `within_unit_ceiling(duration_seconds: float, ceiling_seconds: float) -> bool`

Compare at frame resolution: float noise must never park an owner's FIFO.
