# `utils.ladder_v1`

<small>`utils/ladder_v1.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/ladder_v1.py)</small>

Flagged admission on the durable usage projection; legacy accounts bypass it.

**`_UNRESOLVED`** = `object()`


## Functions

### `account(uid: str, subscription: Any = _UNRESOLVED, *, firestore_client: Any = None)`

### `usage_snapshot(uid: str, subscription: Any = _UNRESOLVED, *, firestore_client: Any = None, session_cache: Any = None) -> dict | None`

### `budget_snapshot(uid: str, subscription: Any = _UNRESOLVED, *, firestore_client: Any = None, session_cache: Any = None)`

### `limit_detail(snapshot: dict) -> dict`

### `enforce_budget(uid: str, *, firestore_client: Any = None) -> bool`

### `enforce_chat_budget(uid: str, *, firestore_client: Any = None) -> bool`

### `feature_allowed(uid: str, feature: str, subscription: Any = _UNRESOLVED) -> bool | None`

### `api_max_reads_per_request(uid: str, subscription: Any = _UNRESOLVED) -> int | None`

Per-request list-read cap for a ladder account.

``None`` means the account is legacy, so callers keep today's shared
ListReadBudget default. This is not wired into routes yet.

### `enforce_daily_cap(uid: str) -> dict | None`
