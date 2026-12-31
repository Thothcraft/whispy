# `database.cap_hold_redrive`

<small>`database/cap_hold_redrive.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cap_hold_redrive.py)</small>

Rotating discovery of existing durable choices and unfinished live sources.

No intent is manufactured here. A cursor advances even past blocked owners so
repeated bounded pages eventually cover every pre-existing obligation.

**`PAGE`** = `5`

**`SNAPSHOT_RPC_TIMEOUT_SECONDS`** = `60.0`

**`PENDING_STATES`** = `('held', 'staging', 'sealing', 'retained')`

**`KINDS`** = `{'choices': ('processing_backlog', 'processing'), 'staging': ('stt_cap_holds', ['staging', 'sealing']), 'cleanup': ('stt`

**`HANDOFF_PAGE`** = `50`


## Functions

### `page(kind: str, *, after: str | None = None, firestore_client = None, limit: int | None = None)`

### `discover(kind: str, *, limit: int | None = None)`

### `fleet_snapshot(firestore_client = None, timeout: float | None = None) -> dict`

Authoritative held and backlog totals for one redrive cadence.

One holds aggregation (count and sum of seconds), one dated-hold count
(``listed_at`` > 0, same index as the oldest row), one oldest ``limit(1)``,
and one backlog sum. ``undated_pending`` is the pending count minus that
dated count: holds with a missing, non-numeric, or non-positive
``listed_at``. The scheduler sweep is the only caller. An empty population
is a real zero, not a missing sample. ``timeout`` bounds each RPC; the
default is env-configurable because the fleet count outruns a per-document
budget (a fixed 10 s budget failed every sweep with RetryError).

## Internal functions

### `_snapshot_timeout(timeout: float | None) -> float`

### `_aggregation_map(results) -> dict`

### `_nonnegative(value) -> float`
