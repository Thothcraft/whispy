# `utils.memory.read_resilience`

<small>`utils/memory/read_resilience.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/read_resilience.py)</small>

Bounded retries for synchronous, read-only MemoryService operations.

The one-second budget limits retry admission (including backoff), not an
in-flight SDK RPC. List reads retain their original wall/document RPC budget;
we never spawn abandoned threads or reset that budget. Writes are excluded.

## class `MemoryReadCircuitOpen(HTTPException)`

### `__init__(self) -> None`

## class `MemoryBackingStoreUnavailable(HTTPException)`

Recoverable backing-store failure for mixed-list reads.

Subclasses ``HTTPException`` so existing callers keep the same 503 body.
``GET /v3/memories`` first-page fallback catches this type instead of
matching ``detail`` strings — a renamed or newly added unavailable
message must not escape to clients as a hard 503.

### `__init__(self, detail: str, *, stream: MemoryBackingStoreStream) -> None`

## class `MemoryReadAdmissionDenied(MemoryBackingStoreUnavailable)`

No store call was admitted; offset fallback must use the same gate.

### `__init__(self) -> None`

## class `RetryAllowance`

Process-wide whole-operation burst and in-flight cap; one token/sec refill, no waiting.

### `__init__(self, *, clock: Callable[[], float] = time.monotonic) -> None`

### `take(self) -> bool`

### `release(self) -> None`

## class `MemoryReadAttempts`

One request's two whole-operation attempts, including offset fallback.

### `__init__(self, deadline: float) -> None`

### `claim(self) -> bool`

## class `_StoreEvidence` *(internal)*

Decorators: `dataclass`

- **`succeeded`** = `bool`
- **`failed`** = `bool`

## class `MemoryReadResilience`

Thread-safe operation circuit plus request and process whole-operation admission.

Three exhausted transient requests open for five seconds. One caller probes
after cooldown; only a successful backing read can close the circuit.

### `__init__(self, *, clock: Callable[[], float] = time.monotonic, sleep: Callable[[float], None] = time.sleep, jitter: Callable[[float, float], float] = random.uniform, allowance: RetryAllowance | None = None) -> None`

### `call(self, operation: str, fn: Callable[[], Any], *, budget: Any = None, single_attempt: bool = False) -> Any`

**Internal methods**

### `_headroom(self, state: MemoryReadAttempts, budget: Any) -> float`

### `_log(self, operation: str, outcome: str, attempts: int, started: float, exc: Exception | None) -> None`

## Functions

### `transient_store_error(exc: Exception) -> bool`

Inspect typed provider causes; never retry validation or scan exhaustion.

### `memory_store_read(fn: Callable[..., Any], *args: Any, **kwargs: Any) -> Any`

Record provider-read evidence even when the service heals/absorbs errors.

### `resilient_memory_read(method: Callable[..., Any]) -> Callable[..., Any]`
