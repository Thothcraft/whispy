# `utils.stt.connect_backoff`

<small>`utils/stt/connect_backoff.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/connect_backoff.py)</small>

Short per-target connect-refusal backoff for the configured live chain.

A burst of provider refusals at the connect seam (post-upgrade 429s, refused
sockets) is transient-capacity evidence local to this process: it is neither
account nor selection-health evidence, so it never feeds those benches. When
the threshold lands inside a sliding window the target is held out for a short
cooldown, then exactly one exclusive probe re-tests it. Refused probes double
the cooldown up to a cap; a real serving proof resets the gate for that target
only. Outstanding pre-open admissions may still reset the gate, while a
successful reset (or a new probe claim) invalidates their late results, so a
stale callback — or one surviving an eviction — can never re-open or corrupt
a recovering target.

**`REFUSAL_THRESHOLD`** = `3`

**`REFUSAL_WINDOW_SECONDS`** = `10.0`

**`INITIAL_COOLDOWN_SECONDS`** = `2.0`

**`MAX_COOLDOWN_SECONDS`** = `10.0`

**`MAX_IDENTITIES`** = `64`

**`PROVIDER_FAMILIES`** = `frozenset({'parakeet', 'modulate', 'soniox', 'deepgram'})`


## class `_TargetState` *(internal)*

### `__init__(self, provider: str, cooldown_seconds: float, threshold: int) -> None`

## class `ConnectLease`

One admission to dial; finish() is idempotent and stale-safe.

### `__init__(self, backoff: 'ConnectRefusalBackoff', state: _TargetState, epoch: int, probe: bool) -> None`

### `finish(self, *, success: bool = False, refused: bool = False) -> None`

## class `ConnectRefusalBackoff`

Process-local thresholded per-target refusal gate with one probe slot.

### `__init__(self, *, threshold: int = REFUSAL_THRESHOLD, window_seconds: float = REFUSAL_WINDOW_SECONDS, initial_cooldown_seconds: float = INITIAL_COOLDOWN_SECONDS, max_cooldown_seconds: float = MAX_COOLDOWN_SECONDS, max_identities: int = MAX_IDENTITIES, clock: Callable[[], float] = time.monotonic, on_event: Callable[[str, str], None] | None = None) -> None`

### `reset(self) -> None`

### `acquire(self, identity: str, *, provider: str = 'unknown', force: bool = False) -> ConnectLease | None`

### `cooldown_until(self, identity: str) -> float`

### `finish_lease(self, lease: ConnectLease, *, success: bool, refused: bool) -> None`

**Internal methods**

### `_event(self, provider: str, event: str) -> None`

### `_state(self, identity: str, provider: str) -> _TargetState`

### `_reset(self, state: _TargetState) -> None`

## Functions

### `connect_backoff() -> ConnectRefusalBackoff`

## Internal functions

### `_bounded_provider(provider: str) -> str`
