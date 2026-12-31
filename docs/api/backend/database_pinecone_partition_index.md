# `database.pinecone_partition_index`

<small>`database/pinecone_partition_index.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/pinecone_partition_index.py)</small>

Owner-scoped Pinecone calls with durable admission before provider mutations.

Each request uses one primary. A failed or ambiguous mutation keeps its pending
marker, preventing migration; searches never fall back to a stale old copy.

**`_FETCH_QUERY_BUDGET_BYTES`** = `16000`


## class `OwnerIndex`

### `__init__(self, index: Any, uid: str, *, index_name: str | None = None, firestore_client: Any = None)`

### `query(self, *, namespace: str, caller: str = 'other', deadline_monotonic: float | None = None, **kwargs: Any) -> Any`

### `fetch(self, *, ids: list[str], namespace: str, **kwargs: Any) -> Any`

### `list(self, *, prefix: str, namespace: str, **kwargs: Any) -> Any`

### `upsert(self, *, vectors: Sequence[Mapping[str, Any]], namespace: str, **kwargs: Any) -> Any`

### `update(self, id: str, *, namespace: str, **kwargs: Any) -> Any`

### `delete(self, *, namespace: str, **kwargs: Any) -> Any`

### `delete_all_copies(self, *, namespace: str, filter: dict) -> None`

### `verify_empty_all_copies(self, *, namespace: str, filter: dict) -> None`

**Internal methods**

### `_key(self, family: str) -> state.PartitionKey`

### `_route(self, family: str) -> str`

### `_check_filter(self, value: Any) -> None`

### `_meter_query(family: str, routed_namespace: str, caller: str, response: Any, *, succeeded: bool) -> None`

`@staticmethod`

### `_check_records(self, records: Any) -> None`

### `_mutate(self, method: str, args: tuple, family: str, kwargs: dict, ids: list[str]) -> Any`

### `_uncertain(self, key: state.PartitionKey, ticket: state.MutationTicket) -> None`

## Functions

### `owner_index(index: Any, uid: str, *, index_name: str | None = None, firestore_client: Any = None) -> OwnerIndex`

## Internal functions

### `_fetch_batches(ids: list[str]) -> Iterator[list[str]]`

### `_field(value: Any, name: str) -> Any`

### `_owner_filter(value: Any, uid: str) -> bool`

### `_body_and_lsn(response: Any) -> tuple[Any, int | None]`

### `_provider_mutation(index: Any, method: str, args: tuple, namespace: str, kwargs: dict) -> tuple[Any, int | None]`
