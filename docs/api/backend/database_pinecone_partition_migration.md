# `database.pinecone_partition_migration`

<small>`database/pinecone_partition_migration.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/pinecone_partition_migration.py)</small>

Copy, reconcile and qualify one owner's vectors before an atomic cutover.

This is an operator service, never a request-time fallback. The source remains
authoritative until both provider freshness and a quiet revision are proven.

**`WRITE_PATHS`** = `frozenset({'vectors/upsert', 'vectors/update', 'vectors/delete'})`

**`NOT_SENT_ERRORS`** = `(httpx.ConnectError, httpx.ConnectTimeout, httpx.PoolTimeout)`

**`SEARCH_SCORE_TOLERANCE`** = `0.001`

**`PAYLOAD_PROOF_MAX_RECORDS`** = `100`

**`PAYLOAD_PROOF_MAX_BYTES`** = `3500000`

**`IDENTITY_FIELDS`** = `{'ns1': ('memory_id',), 'ns2': ('memory_id',), 'ns3': ('screenshot_id',), 'ns4': ('action_item_id',), 'ns_x': ('post_id'`


## class `MigrationNotReady(RuntimeError)`

A failed qualification leaves the old route active.

## class `WriteNotSent(MigrationNotReady)`

The connection failed before any request bytes left: a known no-op, not an unknown outcome.

## class `PartitionTransport`

REST transport retains LSN headers that the normal SDK hides.

### `__init__(self, host: str, api_key: str, *, client: httpx.Client | None = None, write_client: httpx.Client | None = None)`

### `close(self) -> None`

### `call(self, path: str, payload: dict) -> tuple[dict, dict]`

### `owned_pages(self, namespace: str, uid: str) -> Iterator[list[dict]]`

### `write(self, path: str, namespace: str, **payload: Any) -> int`

### `query(self, namespace: str, uid: str, vector: list[float], top_k: int = 10) -> tuple[dict, int]`

### `await_indexed(self, namespace: str, uid: str, vector: list[float], lsn: int) -> int`

### `fresh_inventory(self, namespace: str, uid: str, vector: list[float], lsn: int, groups: dict | None = None) -> set[str]`

### `verify_no_unknown_identities(self, namespace: str, uid: str, probe: list[float], lsn: int, groups: dict) -> None`

### `verify_payloads(self, namespace: str, uid: str, probe: list[float], lsn: int, groups: dict, sizes: dict | None = None) -> None`

Prove every record's fresh payload, packing identity groups into as few queries as fit.

A query's read cost is set by the namespace it scans, not by how many matches it returns, so
fewer, fuller queries prove the same records for less. Each query stays within a response-byte
budget estimated from the copied records' serialized sizes. Without sizes, the old 30-record
groups apply.

## class `OwnerMigration`

### `__init__(self, key: state.PartitionKey, transport: PartitionTransport, *, firestore_client: Any = None)`

### `qualify(self, token: str, *, dimension: int, rollback: bool = False) -> dict`

Return evidence; caller explicitly commits it after user-path tests.

A full owner reconciliation is intentionally used rather than assuming
that the dirty journal enumerates every legacy-ID and filtered deletion.
Active accounts can retry without exposing an incomplete target.

**Internal methods**

### `_route(self) -> state.Route`

### `_copy_admission(self, token: str, ids: list[str], namespace: str, operation_kind: str) -> Iterator[None]`

`@contextmanager`

### `_write(self, token: str, path: str, namespace: str, scoped_ids: list[str], **payload: Any) -> int`

## Functions

### `bounded_upsert_batches(records: list[dict], namespace: str) -> Iterator[list[dict]]`

Keep wide vectors and metadata below Pinecone's 2 MB request limit.

### `record_digest(record: dict) -> str`

### `search_parity(old: list[dict], new: list[dict], tolerance: float = SEARCH_SCORE_TOLERANCE) -> bool`

Raise unless two top-k lists agree up to reordering among near-equal scores.

Every shared ID scores within ``tolerance``; an ID may appear in only one
list solely at the cutoff, tied to the other list's lowest score; and any
pair ranked in opposite order is tied within ``tolerance``. Returns whether
the order was exactly identical.
