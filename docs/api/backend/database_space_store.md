# `database.space_store`

<small>`database/space_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/space_store.py)</small>

Firestore per-space UoW with per-attempt fences and post-commit effects.

Bodies are restartable and obey SDK read-before-write ordering. Standalone
repositories retain each domain operation's original retry policy.

**`T`** = `TypeVar('T')`


## class `FirestoreSpaceTx`

### `__init__(self, space_id: str, client: Any, transaction: Any)`

### `register_commit_fence(self, fence: CommitFence) -> None`

### `after_commit(self, callback: Callable[[], None]) -> None`

### `before_commit(self) -> None`

### `finish_commit(self, committed: bool) -> None`

## class `FirestoreSpaceStore`

### `__init__(self, space_id: str, *, firestore_client: Any = None)`

### `run(self, body: Callable[[SpaceTx], T]) -> T`

### `run_with_contention_retry(self, body: Callable[[SpaceTx], T], *, operation_name: str) -> T`

**Internal methods**

### `_run(self, body, *, operation_name = None)`
