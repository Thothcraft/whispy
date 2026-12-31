# `utils.stt.live_gate`

<small>`utils/stt/live_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_gate.py)</small>

Session-counted binary gate. Pure transitions are also used by Redis CAS.

**`HEALTHY_USERS`** = `2048`

**`FAILURE_RESERVE`** = `8`

**`RECOVERY_REBENCH_MINIMUM`** = `100`

**`RECOVERY_FAST_MINIMUM`** = `20`

**`RECOVERY_FAST_FAILURE_SHARE`** = `0.25`

**`RESET_GENERATION_STRIDE`** = `1000000`


## class `GateState`

Decorators: `dataclass(frozen=True)`

- **`threshold`** = `float`
- **`stage`** = `int`
- **`n`** = `int`
- **`failures`** = `int`
- **`evidence`** = `tuple[float, ...]`
- **`until`** = `float`
- **`strikes`** = `int`
- **`generation`** = `int`
- **`trial_started_at`** = `float`
- **`witnesses`** = `tuple[str, ...]`
- **`recent_failures`** = `tuple[str, ...]`
- **`trial_users`** = `tuple[tuple[str, int, int], ...]`
- **`healthy_window`** = `int`
- **`healthy_users`** = `tuple[tuple[str, int], ...]`
- **`overflow_failures`** = `tuple[str, ...]`

### `decode(cls, raw: dict[str, Any]) -> GateState`

`@classmethod`

### `encode(self) -> dict[str, Any]`

## Functions

### `reset_generation_floor(raw: str | bytes | None) -> int`

### `generation_allows(current: int, captured: int | None, *, connect: bool = False) -> bool`

Connect failures follow ordinary gate changes, never an operator reset.

### `transition(state: GateState, failed: bool, now: float, *, witness: str | None = None, language_only: bool = False, failover_surge: bool = False, block_full_share: bool = False) -> GateState`

### `begin_trial(state: GateState, now: float) -> GateState`

## Internal functions

### `_increments(gate: float) -> tuple[tuple[float, float], ...]`

`@lru_cache(maxsize=16)`

### `_promote_trial(state: GateState, now: float, *, block_full_share: bool = False) -> GateState`

Promote a trial stage purely from already-admitted evidence and dwell.
