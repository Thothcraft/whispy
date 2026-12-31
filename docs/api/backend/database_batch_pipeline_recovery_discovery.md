# `database.batch_pipeline_recovery_discovery`

<small>`database/batch_pipeline_recovery_discovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_recovery_discovery.py)</small>

Shared leased-recovery contract and process state below caller utilities.

**`_ENTRY_LOCK`** = `threading.Lock()`

**`_EVENTS`** = `frozenset({'entry', 'eligible', 'selected', 'pg_attempt', 'primary', 'candidate', 'useful_candidate', 'completed', 'erro`


## class `RecoveryCaller(StrEnum)`

- **`UNKNOWN`** = `'unknown'`
- **`PUMP`** = `'pump_recovery'`
- **`SERVING`** = `'serving_maintenance'`
- **`RECONCILE`** = `'serving_reconcile'`

## class `RecoveryDiscoveryReason(StrEnum)`

- **`ENTRY`** = `'entry'`
- **`BYPASS`** = `'bypass'`
- **`UNKNOWN_CALLER`** = `'unknown_caller'`
- **`POLICY_UNSET`** = `'policy_unset'`
- **`POLICY_INVALID`** = `'policy_invalid'`
- **`UNSELECTED`** = `'unselected'`
- **`DISABLED`** = `'disabled'`
- **`EXCLUDED`** = `'excluded'`
- **`COVERAGE_UNKNOWN`** = `'coverage_unknown'`
- **`SAFETY_SWEEP`** = `'safety_sweep'`
- **`BACKLOG`** = `'backlog'`
- **`HINT_INELIGIBLE`** = `'hint_ineligible'`
- **`INDEX`** = `'index'`
- **`ERROR`** = `'error'`
- **`TIMEOUT`** = `'timeout'`
- **`RETURNED`** = `'returned'`
- **`TRANSITION`** = `'transition'`
- **`NO_TRANSITION`** = `'no_transition'`
- **`UNKNOWN`** = `'unknown'`

## class `RecoveryExposure`

Decorators: `dataclass(frozen=True)`

- **`bps`** = `int`

### `__post_init__(self)`

### `parse(cls, raw: object) -> RecoveryExposure | None`

`@classmethod`

### `selected(self, namespace: str, caller: RecoveryCaller, wall_time: float) -> bool`

## class `RecoveryQuery`

One actual leased caller entry, including primary-only factory bypasses.

### `__init__(self, store: Any, now: float, limit: int, caller: object, *, clock: Callable[[], float] = time.monotonic, wall_clock: Callable[[], float] = time.time)`

### `record_event(self, event: str, reason: str, *, source: str = 'none') -> None`

### `__enter__(self) -> RecoveryQuery`

### `__exit__(self, kind, value, traceback) -> None`

### `primary(self, reason: str, read: Callable[[], list[str]] | None = None) -> list[str]`

### `discover(self) -> list[str]`

### `candidate(self, useful: bool) -> None`

### `needs_primary(self) -> bool`

### `policy_current(self) -> bool`

## Functions

### `metric_namespace(namespace: str) -> str`

### `primary_failure_generation(namespace: str) -> int`
