# `database.funded_usage_session`

<small>`database/funded_usage_session.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/funded_usage_session.py)</small>

Finite legacy processing allowance: closed-hour totals plus current-hour reads.

**`MAX_BUDGET_SESSIONS`** = `1024`


## class `LegacyUsageSession`

### `__init__(self)`

### `read(self, uid: str, launch: datetime, *, firestore_client: Any = None) -> dict`

## class `BudgetSession`

Decorators: `dataclass`

- **`firestore_client`** = `Any`
- **`lock`** = `Any`
- **`units`** = `UsageUnitsSession`
- **`legacy`** = `LegacyUsageSession`

## Functions

### `read_month(uid: str, now: datetime, launch: datetime, *, firestore_client: Any = None)`

### `client_identity(firestore_client: Any = None) -> int | None`

Identity, not equality/hashability: injected stores must never share totals.

### `budget_session(uid: str, *, firestore_client: Any = None) -> Iterator[BudgetSession]`

`@contextmanager`

Borrow one serialized UID/client session; keep at most 1024 cached entries.

Sessions retain reduced closed-bucket totals, with a 900-second full refresh
owned by the underlying readers. Eviction never invalidates an active
borrow; a later borrow of an evicted key simply starts cold.
