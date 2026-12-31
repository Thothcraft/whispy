# `database.ports.base`

<small>`database/ports/base.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/ports/base.py)</small>

Backend-neutral, per-space units of work. Personal space ids equal user ids.

**`T`** = `TypeVar('T')`


## class `RevisionConflict(Exception)`

### `__init__(self, space_id: SpaceId, entity: str, entity_id: str, current_revision: int)`

## class `MutationConflict(Exception)`

### `__init__(self, mutation_id: str)`

## class `Page(Generic[T])`

Decorators: `dataclass(frozen=True)`

- **`items`** = `list[T]`
- **`next_cursor`** = `str | None`

## class `CommitFence(Protocol)`

### `before_commit(self) -> None`

### `after_commit(self, committed: bool) -> None`

## class `SpaceTx(Protocol)`

Restartable transaction body; complete all reads before the first write.

A1 does not buffer writes. A second read-then-write operation after a write
is invalid on Firestore. Do not perform external IO or irreversible effects.

### `space_id(self) -> SpaceId`

`@property`

### `folders(self) -> FoldersTx`

`@property`

### `people(self) -> PeopleTx`

`@property`

### `action_items(self) -> ActionItemsTx`

`@property`

### `goals(self) -> GoalsTx`

`@property`

### `workstreams(self) -> WorkstreamsTx`

`@property`

### `register_commit_fence(self, fence: CommitFence) -> None`

## class `SpaceStore(Protocol)`

### `run(self, body: Callable[[SpaceTx], T]) -> T`

### `run_with_contention_retry(self, body: Callable[[SpaceTx], T], *, operation_name: str) -> T`
