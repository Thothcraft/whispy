# `services.users.data_export_iterators`

<small>`services/users/data_export_iterators.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/users/data_export_iterators.py)</small>

## class `SpooledExportIterator`

Read chunks out of a finished export spool, closing it exactly once.

Unlike a suspended generator, ``close()`` releases the spool even when the
iterator was never started — the response layer may tear down before the
first chunk is sent.

### `__init__(self, export_spool: IO[str]) -> None`

### `__iter__(self) -> 'SpooledExportIterator'`

### `__next__(self) -> str`

### `close(self) -> None`

## class `PortabilityScopedIterator`

Bind a PortabilityReadContext to each step of a sync export generator.

The context variable is set only for the duration of each ``next()`` so a
suspended generator never leaks the scope into unrelated reads, and a worker
thread copy cannot strand it. Cancellation is checked around every step and
``close()`` always reaches the underlying generator exactly once.

### `__init__(self, source: Iterator[str], context: PortabilityReadContext) -> None`

### `__iter__(self) -> 'PortabilityScopedIterator'`

### `__next__(self) -> str`

### `close(self) -> None`

## Functions

### `iter_user_subcollection(uid: str, collection_name: str, *, firestore_client: Any | None = None) -> Iterator[Mapping[str, Any]]`

Stream one user-owned primary collection without loading it in memory.

### `iter_user_nested_subcollection(uid: str, parent_collection_name: str, child_collection_name: str, *, firestore_client: Any | None = None) -> Iterator[Mapping[str, Any]]`

Stream user-visible records nested below one user-owned collection.
