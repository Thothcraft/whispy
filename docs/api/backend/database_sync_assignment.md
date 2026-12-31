# `database.sync_assignment`

<small>`database/sync_assignment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_assignment.py)</small>

Legacy sync assignment transaction runner, shared write codec and sub-phase clock.

## class `SyncAssignmentDiscovery`

One bounded discovery per call, reused across read-only target rerouting.

### `__init__(self, lineage_eligible: bool)`

### `plan_kwargs(self) -> dict`

### `discover(self, user_ref, incoming, find_candidates)`

### `run(self, assign, attempted_canonical, discover)`

## class `SyncAssignmentClock`

Accumulates assign_sync_conversation sub-phases for one bounded log line.

Disabled clocks are no-ops, so the transaction body needs no branches.
``plan`` excludes the nested ``encode`` time. ``commit`` is the final
commit after the last transaction body; ``retry`` is the remaining
transaction time (failed commits, rollbacks, backoff and size retries).

- **`PHASES`** = `('live_overlap', 'fence', 'plan', 'encode', 'persist', 'transaction', 'index')`

### `__init__(self, logger, *, enabled: bool)`

### `attempt(self)`

### `body_done(self)`

### `timed(self, phase: str)`

`@contextmanager`

### `call(self)`

`@contextmanager`

Wraps the whole call; logs one line on success or failure when enabled.

### `log(self, outcome: str, exception_type: str | None)`

## Functions

### `encode_sync_assignment_plan(uid: str, client: Any, transaction: Any, payload: dict, current: dict | None) -> dict`

### `run_sync_assignment(client: Any, assign: Any, full_ids: frozenset[str], *, retry_contention: bool = False)`
