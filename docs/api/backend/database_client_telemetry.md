# `database.client_telemetry`

<small>`database/client_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/client_telemetry.py)</small>

Durable client telemetry: owner+event dedup and daily aggregates.

Accepted counters live in Firestore day documents updated in the same
transaction as the dedup claim. Process-local Prometheus counters are not
this store. Document access is by id so retention filtering does not depend
on a collection scan.

**`RATE`** = `'client_telemetry_rate'`

**`DEDUP`** = `'client_telemetry_dedup'`

**`OBSERVATIONS`** = `'client_telemetry_observations'`

**`ATTEMPTS`** = `'client_telemetry_attempts'`

**`DAYS`** = `'client_telemetry_days'`

**`DAY_SHARDS`** = `'client_telemetry_day_shards'`

**`ROSTER`** = `'client_telemetry_channel_roster'`

**`_MAX_DAY_BYTES`** = `900000`


## class `RetryableTransaction(Exception)`

The memory transaction fixture asks the caller to rerun the callback.

## Functions

### `doc_id(*parts: str) -> str`

### `dedup_document_id(owner: str, event_id: str) -> str`

### `recent_owner_ids(*, limit: int = 256) -> set[str]`

Owner hashes with recent ingest activity, from the rate-limiter collection.

Best-effort roster hint source: the rate doc per owner carries the owner's
hashed id (doc_id(owner)) but not the raw id, so the roster is keyed by the
same hash. Enrollment stores the document under that hash as well.

### `ref(client: Any, collection: str, document_id: str) -> Any`

### `run_telemetry_transaction(client: Any, callback: Any) -> Any`

### `accept_batch(owner: str, payload: Any, *, firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

Validate and durably accept one batch for the authenticated owner.

### `merge_day_shards(day: str, shards: dict[str, dict[str, Any]]) -> dict[str, Any]`

Additively fold shard documents into a day-shaped document.

A voice observation's shard is chosen per operation id, so the same voice
key legitimately appears in several shards — every counter, duration and
voice row must SUM across shards (take-first would silently drop counts
and break owner-isolation totals).

### `load_day_merged(client: Any, day: str) -> tuple[dict[str, Any] | None, dict[str, dict[str, Any]]]`

Load a day summary plus its shard documents.

Returns (summary, shards_by_id). A legacy day (no manifest) yields shards
from the summary itself so old documents keep querying unchanged.

### `merge_day_for_query(summary: dict[str, Any], shards: dict[str, dict[str, Any]]) -> dict[str, Any]`

Summary fields + shard series/voice, shaped exactly like a legacy day doc.

### `seal_day(day: str, *, firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

Record a rollup health receipt. A recent event alone does not seal a day.

### `query_aggregates(*, days: int, channel: str, firestore_client: Any = None, now: datetime | None = None, channel_by_actor: dict[str, str] | None = None) -> dict[str, Any]`

Read durable daily aggregates. Store errors become telemetry_unavailable.

### `query_is_stale(*, days: int, channel: str, firestore_client: Any = None, now: datetime | None = None, channel_by_actor: dict[str, str] | None = None) -> tuple[dict[str, Any], bool]`

### `purge_expired_aggregates(*, firestore_client: Any = None, now: datetime | None = None) -> list[str]`

Delete day documents older than the 90-day aggregate retention.

Query filtering already hides them. Dedup rows expire logically after 48
hours even if the document is still physically present.

### `observation_visible(document: dict[str, Any], now: datetime) -> bool`

## Internal functions

### `_read(transaction: Any, client: Any, collection: str, document_id: str) -> dict[str, Any] | None`

### `_read_direct(client: Any, collection: str, document_id: str) -> dict[str, Any] | None`

### `_accept(transaction: Any, client: Any, owner: str, observations: list[dict[str, Any]], now: datetime) -> dict[str, Any]`

### `_write_plan(transaction: Any, client: Any, owner: str, plan: dict[str, Any], previous_days: dict[str, dict[str, Any]], previous_shards: dict[str, dict[str, Any]] | None = None) -> None`
