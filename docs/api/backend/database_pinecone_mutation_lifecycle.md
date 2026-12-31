# `database.pinecone_mutation_lifecycle`

<small>`database/pinecone_mutation_lifecycle.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/pinecone_mutation_lifecycle.py)</small>

Bounded, process-local shutdown bookkeeping; Firestore remains authoritative.

Reservations close the race between admission and shutdown without holding a
process-wide lock over Firestore IO. A late admission settles before returning
to its provider caller. No provider work is retried by this registry.

**`PENDING`** = `Gauge('omi_pinecone_mutations_inflight', 'Process-local admitted or admitting Pinecone mutations')`

**`UNCERTAIN`** = `Counter('omi_pinecone_mutation_uncertain_marks_total', 'Successful uncertain settlement calls')`

**`DRAIN_ERRORS`** = `Counter('omi_pinecone_mutation_drain_errors_total', 'Failed shutdown settlement calls')`


## class `MutationRegistry`

### `__init__(self, limit: int = 4096, *, grace_seconds: float = 3.0)`

### `reserve(self, identity: tuple) -> None`

### `start(self) -> None`

Allow a fresh application lifespan only after the previous one drained.

### `activate(self, identity: tuple, settle: Callable[[], Any]) -> bool`

### `discard(self, identity: tuple) -> None`

### `drain(self) -> int`

Close admission, allow normal completion, then mark stragglers uncertain.

Failed writes remain registered for a subsequent drain attempt. Already
admitting transactions settle in their own thread before provider IO.
SIGKILL/OOM and unavailable Firestore cannot be repaired in process.

## Functions

### `install_shutdown_drain(drain: Callable[[], Any]) -> Callable[[], None]`

Schedule settlement on SIGTERM before Uvicorn waits for active requests.

Only chain an installed server handler. Standalone jobs, default/ignored
signals and event loops hosted outside the main thread are left alone.
The signal handler only schedules work; it never locks the registry or
performs provider/Firestore IO.

### `async drain_on_shutdown(drain: Callable[[], Any], *, timeout: float = 5.0) -> None`

Reserve grace for audio/client cleanup even when Firestore is unavailable.

Timeout stops waiting, not the worker: settlement may continue during the
remaining platform grace. It never asserts that the provider has stopped.
