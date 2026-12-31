# `database.client_telemetry_ops`

<small>`database/client_telemetry_ops.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/client_telemetry_ops.py)</small>

Operational entrypoints for the client telemetry collector.

sol blockers closed here:
- seal_day had no production caller: `seal_settled_day` is the cron-invocable,
  late-arrival-aware wrapper (refuses to seal today or a day with an in-flight
  write; idempotent re-seal refreshes the receipt after late arrivals).
- retention beyond query hiding: `purge_expired_observations` physically deletes
  dedup/observation/attempt documents whose `expires_at` has passed (the 30-day
  restricted-observation / 48-hour dedup budgets are stamped on write).
- actor/channel classification: `channel_roster` supplies the durable roster the
  router hands to `query_is_stale`; unmatched actors are excluded only once the
  roster is populated, otherwise the feed stays honestly partial.

**`PURGE_BATCH`** = `300`


## Functions

### `seal_settled_day(day: str, *, firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

Seal a *settled* day (strictly before today, UTC).

Late-arrival aware: a day may still receive late observations for up to the
aggregate-retention window, so sealing is idempotent — re-running refreshes
the receipt. Refuses today (unsettled) and refuses a day whose last accepted
write is younger than STALE_AFTER (a batch may be in flight).

### `enroll_channel(owner: str, channel: str, *, firestore_client: Any = None, now: datetime | None = None) -> dict[str, Any]`

Register an actor's channel in the durable roster.

### `channel_roster(owners: set[str], *, firestore_client: Any = None) -> dict[str, str] | None`

Read the roster subset for `owners`.

Returns None when the roster collection is empty (deployment has not been
seeded): the query then stays honestly `classification_partial` instead of
pretending unknown actors were classified.

### `purge_expired_observations(*, firestore_client: Any = None, now: datetime | None = None, batch_limit: int = PURGE_BATCH) -> dict[str, int]`

Physically delete expired dedup/observation/attempt documents.

Contract retention is stamped on write (dedup 48h, observations 30d, owner
joins ride the observation document). This is the durable cleanup pass the
contract requires beyond query-time hiding. Returns per-collection counts.

## Internal functions

### `_telemetry_ref(client: Any, collection: str, document_id: str) -> Any`

Module-bound passthrough so tests patching store internals keep working.

### `_default_client()`

### `_require_day(day: str) -> None`

### `_telemetry_read_direct(client: Any, collection: str, document_id: str) -> dict[str, Any] | None`
