# `utils.dream_capacity`

<small>`utils/dream_capacity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_capacity.py)</small>

Fail-closed Dream reservation admission and bounded concurrency slots.

**`SLOT_SECONDS`** = `240`

**`COOLDOWN_SECONDS`** = `RESERVATIONS[DREAM_MODEL].saturation_seconds`

**`RELEASE`** = `"if redis.call('get',KEYS[1]) == ARGV[1] then return redis.call('del',KEYS[1]) else return 0 end"`


## class `LocalCapacity`

Decorators: `dataclass`

- **`cooldowns`** = `dict[str, float]`
- **`slots`** = `dict[int, tuple[str, float]]`

## Functions

### `log_wait(model, *, source)`

### `gateway_probe_enabled()`

Kill switch for the gateway reservation probe; on unless 0/false/off/no.

### `on_demand_allowed(owner_allowlisted)`

### `async available_model(*, mode = 'reserved', owner_allowlisted = False)`

### `async mark_saturated(model)`

### `async wait_for_capacity(deadline, required_seconds, *, clock = None, mode = 'reserved', owner_allowlisted = False)`

Recheck with capped exponential jitter, keeping the caller's session and deadline.

### `async claim(limit, *, slot_seconds = SLOT_SECONDS, mode = 'reserved', owner_allowlisted = False)`

### `async release(slot)`

## Internal functions

### `_local_state(key)`

`@lru_cache(maxsize=1)`

### `_local()`

### `_decision(model, reason, *, waiting = False, source = 'evidence')`

### `_vertex_tokens()`

`@lru_cache(maxsize=1)`

### `async _probe(model, location)`

### `_release_local(token)`
