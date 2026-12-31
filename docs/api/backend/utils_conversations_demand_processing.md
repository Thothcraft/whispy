# `utils.conversations.demand_processing`

<small>`utils/conversations/demand_processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/demand_processing.py)</small>

Redis scheduling index over durable finalization / sync outbox obligations.

Cloud Tasks remains the wakeup owner; Redis contains IDs and scheduling metadata
only. Losing Redis fails eager, leaving durable retries and reconciliation intact.
No Firestore read is performed by admission, promotion or queue-age publication.

**`AGE`** = `Gauge('omi_demand_processing_queue_age_seconds', 'Oldest waiting obligation by tier', ['tier'])`

**`EVENTS`** = `Counter('omi_demand_processing_total', 'Demand scheduling outcomes', ['outcome'])`

**`PREFIX`** = `'demand-processing:v1:'`

**`TTL`** = `2 * 86400`


## Functions

### `prefix() -> str`

### `client()`

### `owner_key(uid: str) -> str`

### `tier(last_open: float | None, open_until: float, now: float) -> int`

### `user_tier(uid: str, *, now: float | None = None, redis = None) -> int`

### `schedule(uid: str, obligation: str, payload: dict, binding: dict, name: str, *, now: float | None = None, not_before: float | None = None, effects_only: bool = False, immediate: bool = False) -> bool`

Index after durable acceptance, then enqueue. False means use the eager path.

### `promote(uid: str, *, hours: int = 6, limit: int | None = 100, now: float | None = None) -> dict`

Wake only this authenticated owner's indexed debt, newest first, without database scans.

### `promote_conversation_effects(uid: str, conversation_id: str) -> None`

### `observe_surface(uid: str, session: str, payload: dict, *, now: float | None = None) -> None`

### `admit(obligation: str, *, now: float | None = None, token: str | int | None = None) -> bool`

Ready 0 -> 1 -> 2. Overdue debt escapes starvation with one minute headroom.

Scheduling waits happen before any durable claim, so they spend no processing
retry budget. Remove admitted rows from the waiting index; durable leases own
execution and the existing reconciler repairs crashes.

### `process_recent(uid: str, *, hours: int = 6, limit: int = 20) -> dict`

### `queue_age(priority: int) -> float`

### `lazy_enrichment_enabled(uid: str) -> bool`

## Internal functions

### `_fallback() -> None`

### `_wake(row: dict, *, immediate: bool = False, now: float | None = None) -> None`

### `_promote_member(uid: str, obligation: str, r: Any, now: float) -> bool`
