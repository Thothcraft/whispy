# `database.firestore_tier_context`

<small>`database/firestore_tier_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/firestore_tier_context.py)</small>

Best-effort request-owner attribution; never an entitlement authority.

Only subscriptions already read by business code warm this local projection.
There is no cache loader and no I/O on either the request or probe path.

**`TIER_VALUES`** = `PLAN_TYPE_VALUES | frozenset(WIRE_PLAN_ALIASES) | {'unattributed', 'other'}`

**`_TTL_SECONDS`** = `60`

**`_MAX_ENTRIES`** = `4096`


## class `_RequestOwner` *(internal)*

Decorators: `dataclass`

- **`uid`** = `str | None`
- **`tier`** = `str`
- **`expires_at`** = `float`
- **`closed`** = `bool`

## class `FirestoreTierMiddleware`

Pure ASGI lifetime boundary, including HTTP streams and WebSockets.

### `__init__(self, app: Any)`

### `async __call__(self, scope: Any, receive: Any, send: Any) -> None`

## Functions

### `bounded_tier(value: Any) -> str`

### `bind_request_owner(uid: str) -> None`

Called only after authentication. A cold/contended cache adds no read.

### `observe_subscription(uid: str, subscription: Any) -> None`

Project an already-read stored subscription, never a synthesized default.

Mirror the existing validity boundary conservatively: active stored basic,
or paid through period end (including pending cancellation). Missing/expired
paid state stays unattributed instead of manufacturing a basic observation.

### `invalidate_subscription(uid: str) -> None`

Best-effort invalidation around existing subscription writes.

### `current_tier(uid: str | None = None) -> str`

The hot probe path: no lock, cache lookup, uid label, logging, or I/O.
