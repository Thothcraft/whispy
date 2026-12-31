# `utils.batch_pipeline.shadow_worker`

<small>`utils/batch_pipeline/shadow_worker.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/shadow_worker.py)</small>

Idle-only use of the existing pump's exclusive GPU chain and model instances.

## class `ShadowRunner`

### `__init__(self, repository, recovery: Callable[[str], object], *, process_index: int | None = None)`

### `async maintain(self)`

### `async close(self)`

### `async run_once(self, pump, *, capacity)`

**Internal methods**

### `async _run_idle(self, pump, capacity)`

### `async _late_take(self, task)`

### `async _recover(self, segment)`
