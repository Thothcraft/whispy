# `database.cells.store`

<small>`database/cells/store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/store.py)</small>

Doc-mode space transactions; adapted from jobstore/postgres_store.py strict 2PL.

Bodies are retried and must be pure: no external calls. The sole flush path holds
all document locks before allocating from the space head, which remains locked to
commit. Domain adapters register separately; this library has no serving callers.

**`T`** = `TypeVar('T')`

**`MAX_SERIALIZATION_RETRIES`** = `8`

**`LOCK_TIMEOUT`** = `'2s'`


## class `RunResult(Generic[T])`

Decorators: `dataclass`

- **`value`** = `T`
- **`replayed`** = `dict[str, int]`

## class `_Mutation` *(internal)*

Decorators: `dataclass`

- **`entity`** = `str`
- **`entity_id`** = `str`
- **`doc`** = `dict[str, Any] | None`
- **`feed`** = `bool`
- **`expected_rev`** = `int | None`
- **`client_mutation_id`** = `str | None`
- **`fingerprint`** = `str | None`
- **`author_uid`** = `str`

### `op(self) -> str`

`@property`

### `receipt_fingerprint(self) -> str`

`@property`

## class `CellTransaction`

Buffered, retried space view. Reads lock rows (or missing keys) to commit.

### `__init__(self, conn: Any, space_id: str, actor_uid: str, now: float)`

### `get(self, entity: str, entity_id: str) -> dict[str, Any]`

### `get_with_rev(self, entity: str, entity_id: str) -> tuple[int, dict[str, Any]] | None`

### `receipt_seq(self, client_mutation_id: str) -> int | None`

### `seq_as_of(self, entity: str, entity_id: str, ts: float) -> int | None`

### `put(self, entity: str, entity_id: str, doc: dict[str, Any], *, feed: bool = True, expected_rev: int | None = None, client_mutation_id: str | None = None, fingerprint: str | None = None, author_uid: str | None = None) -> None`

### `delete(self, entity: str, entity_id: str, *, feed: bool = True, expected_rev: int | None = None, client_mutation_id: str | None = None, fingerprint: str | None = None, author_uid: str | None = None) -> None`

### `flush(self) -> dict[str, int]`

**Internal methods**

### `_lock_read(self, entity: str, entity_id: str) -> tuple[int, dict[str, Any]] | None`

### `_buffer(self, entity: str, entity_id: str, doc: dict[str, Any] | None, *, feed: bool = True, expected_rev: int | None = None, client_mutation_id: str | None = None, fingerprint: str | None = None, author_uid: str | None = None) -> None`

## class `CellStore(Feed, Purge, Receipts)`

### `__init__(self, pool: Pool)`

### `enroll_space(self, space_id: str, *, now: float) -> None`

Enrollment/backfill only. Never revive a previously wiped identity.

### `run(self, space_id: str, body: Callable[[CellTransaction], T], *, actor_uid: str, now: float) -> RunResult[T]`

### `read_doc(self, space_id: str, entity: str, entity_id: str) -> dict[str, Any]`

### `head(self, space_id: str) -> tuple[int, int]`

### `bump_epoch(self, space_id: str, *, now: float) -> int`
