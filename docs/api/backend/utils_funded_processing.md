# `utils.funded_processing`

<small>`utils/funded_processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/funded_processing.py)</small>

One flagged funded-compute admission boundary, shared by every producer.

Warm checks read only the open hour/day buckets, never scan a month per LLM
call. Each dispatch rechecks admission against current usage.

**`_UNSET`** = `object()`


## Functions

### `enabled(uid: str, lane: str | None = None) -> bool`

Owner surfaces use any lane; processing dispatches supply batch explicitly.

### `consent_allows(uid: str) -> bool`

A chosen backlog grant cannot authorize later dispatches after reset.

### `backlog_consent(uid: str, period: str)`

`@contextmanager`

### `allowance(uid: str, *, subscription: Any = _UNSET, usage: Any = _UNSET, firestore_client: Any = None)`

### `paid_owner(uid: str) -> bool`

Held-content recovery spends only for an owner on an active paid plan (David, 2026-11-01).

Read on every call, never cached, so a downgrade or lapse stops recovery at
the next decision. An unreadable entitlement fails closed: the audio stays held.

### `monthly_usage(uid: str) -> dict`

Subscription reporting shares closed-hour totals instead of rescanning every poll.

### `processing_allowed(uid: str, *, firestore_client: Any = None) -> bool`

### `capacity(value: Any) -> tuple[float | None, float | None]`

Units and budget, or None for the catalog's explicit unlimited marker.

### `period_id() -> str`

### `scoped(fn)`
