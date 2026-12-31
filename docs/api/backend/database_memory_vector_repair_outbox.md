# `database.memory_vector_repair_outbox`

<small>`database/memory_vector_repair_outbox.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_vector_repair_outbox.py)</small>

Canonical vector repair/purge outbox record builder (WS-G7).

**`VECTOR_REPAIR_PURGE_OUTBOX_EVENT_TYPE`** = `'vector_repair_purge'`

**`VECTOR_REPAIR_PURGE_OUTBOX_SCHEMA_VERSION`** = `1`


## Functions

### `build_vector_repair_purge_outbox_records(*, uid: str, candidates: List[Dict[str, Any]], queued_at: Optional[datetime] = None) -> List[Dict[str, Any]]`

Transform stale vector repair/purge candidates into deterministic outbox records.

This is a durable, fake-injectable seam only: records are suitable for
`users/{uid}/memory_outbox/{record_id}` persistence or an injected test
writer, but this module does not call Pinecone or perform deletion/repair.
The stable record id is the idempotency contract for retrying the same stale
vector observation.

### `write_vector_repair_purge_outbox_records(*, db_client: Any, records: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

Persist prepared vector repair/purge records with stable ids.

The function is deliberately small and fake-friendly. Callers may inject a
different writer in unit tests or in a future Cloud Tasks/worker seam. A
later production worker must still implement tombstone precedence, retries,
error telemetry, and real Pinecone delete/repair; this helper only persists
deterministic pending records.

## Internal functions

### `_record_id(*, uid: str, vector_id: str, memory_id: str, reason: str, required_projection_commit_id: str, required_account_generation: int) -> str`

### `_required_str(value: Dict[str, Any], key: str) -> str`

### `_required_int(value: Dict[str, Any], key: str) -> int`
