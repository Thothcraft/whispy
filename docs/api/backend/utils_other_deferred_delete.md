# `utils.other.deferred_delete`

<small>`utils/other/deferred_delete.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/deferred_delete.py)</small>

Single-thread deferred-deletion scheduler.

Replaces the previous pattern of parking an executor thread in
time.sleep(480) per file: at sync volume that kept ~70% of
storage_executor's 128 threads asleep as ad-hoc timers, which is what
drove the pool's repeated saturation (#7531). One daemon thread and a
due-time heap handle any number of pending deletions.

Best-effort by design: pending deletions are lost on process death, same
as the sleeping threads were; the syncing bucket's lifecycle rule is the
backstop.

## class `DeferredDeleter`

### `__init__(self, delete_fn: Callable[[str], None], name: str = 'deferred-delete-janitor')`

### `schedule(self, path: str, delay_seconds: float) -> None`

Schedule path for deletion after delay_seconds. O(log n), never blocks.

### `pending_count(self) -> int`

**Internal methods**

### `_run(self) -> None`
