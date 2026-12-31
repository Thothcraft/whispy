# `database.proactivity_budget`

<small>`database/proactivity_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/proactivity_budget.py)</small>

Hard daily money authority; Redis leases never own or refund dollars.

**`_RELEASE`** = `"if redis.call('GET', KEYS[1]) == ARGV[1] then return redis.call('DEL', KEYS[1]) else return 0 end"`


## class `BudgetAuthority`

### `__init__(self, *, firestore_client: Any = None, redis_client: Any = None, clock = utc_now)`

### `reserve(self, *, uid: str, item_id: str, producer: str, call_id: str, envelope: AttemptEnvelope) -> Reservation`

### `settle(self, *, reservation: Reservation, event: Any) -> bool`

### `release_unsent(self, *, reservation: Reservation) -> bool`

**Internal methods**

### `_settle(self, reservation: Reservation, *, cost: int | None, attempt_id: str, provider: str, model: str, released: bool) -> bool`
