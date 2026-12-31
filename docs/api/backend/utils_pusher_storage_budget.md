# `utils.pusher_storage_budget`

<small>`utils/pusher_storage_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_storage_budget.py)</small>

Non-waiting, process-local admission for queued/running custody PCM only.

**`MIN_STORAGE_PCM_BUDGET_MB`** = `27`


## class `StoragePcmBudget`

### `__init__(self, limit: int)`

### `admit(self, size: int, *, tail: bool = False) -> bool`

Roll back a failed acquire, including an error after mutation.

### `settle(self, size: int) -> None`

Retire exactly this reservation even if release raises.

### `acquire(self, size: int, *, tail: bool = False) -> bool`

### `release(self, size: int) -> None`

## class `RetainedPcmWindow`

Original socket buffers, moved without copying at a refused boundary.

They remain charged to that socket's existing 20 MiB ByteBudget. Owner,
timestamps and exact frame checkpoints cannot follow a conversation switch.

Decorators: `dataclass`

- **`payload`** = `bytearray`
- **`frames`** = `list[dict]`
- **`conversation_id`** = `str | None`
- **`start`** = `float | None`

## Functions

### `storage_pcm_budget_bytes() -> int`
