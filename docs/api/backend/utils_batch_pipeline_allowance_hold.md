# `utils.batch_pipeline.allowance_hold`

<small>`utils/batch_pipeline/allowance_hold.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/allowance_hold.py)</small>

Allowance parking, independent of compute retries and ordered-result discovery.

The owner cursor is a discovery hint, never permission to spend. Every released
unit still goes through the worker's normal, current admission decision.

**`CHECK_SECONDS`** = `300`

**`CLAIM_SECONDS`** = `120`


## class `AllowanceHolds`

### `__init__(self, store, entitlement)`

### `tick(self, now: float, *, owners: int = 20, page_size: int = 100) -> int`

`@read_origin('job:batch_allowance_hold:tick')`

**Internal methods**

### `_revoke(self, segment: str, now: float) -> None`

### `_owner(self, key: str, now: float, page_size: int) -> int`

## Functions

### `generation(snapshot: dict, now: float) -> str`

Effective authority and its reset periods, never usage counters or content.

### `entitlement(uid: str, now: float, previous: str | None) -> tuple[str, bool]`
