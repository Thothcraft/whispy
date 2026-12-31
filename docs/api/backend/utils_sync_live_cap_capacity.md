# `utils.sync.live_cap_capacity`

<small>`utils/sync/live_cap_capacity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_cap_capacity.py)</small>

Conservative blocks of minute slots; no quota RPC on the steady write path.

**`BLOCK_GROUPS`** = `64`

**`SLOT_BYTES`** = `MAX_OBJECT_BYTES + 128`

**`BLOCK_BYTES`** = `(BLOCK_GROUPS + 1) * SLOT_BYTES`

**`MAX_MONTHLY_BYTES`** = `8 * 1024 ** 3`

**`MAX_MONTHLY_GROUPS`** = `100000`


## class `StorageQuotaExceeded(RuntimeError)`

A monthly held-audio reservation would exceed the configured quota.

## class `Capacity`

Decorators: `dataclass`

- **`uid`** = `str`
- **`month`** = `str`
- **`identity`** = `str`
- **`used`** = `int`

### `consume(self) -> None`

## Functions

### `acquire(uid: str, month: str, identity: str | None = None) -> Capacity`

### `release(capacity: Capacity) -> None`
