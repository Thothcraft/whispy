# `utils.sync.held_piece_split`

<small>`utils/sync/held_piece_split.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/held_piece_split.py)</small>

Atomically delegate a frozen held piece to hash-fenced uncovered source slices.

**`MAX_CHILDREN`** = `32`

**`MAX_PLAN_PIECES`** = `256`

**`MAX_CHECKPOINT_BYTES`** = `600000`


## Functions

### `attempt_floor(entry: dict[str, Any]) -> int`

### `children(uid: str, hold_id: str, name: str, path: str, context: dict[str, Any], entry: dict[str, Any], decision: HeldProof, attempt: int) -> dict[str, Any]`

### `async delegate(uid: str, snapshot: Any, row: dict[str, Any], piece: tuple[str, str, dict[str, Any], HeldProof, int], plan: dict[str, Any], receipts: dict[str, Any], processed: set[str], *, save: Callable[..., Awaitable[bool]]) -> bool`

No parent ACK exists until every child pointer commits in the same fence.
