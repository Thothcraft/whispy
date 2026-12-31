# `utils.episodes.boundary_store`

<small>`utils/episodes/boundary_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/boundary_store.py)</small>

Durable, idempotent meeting signals and a bounded edge index (document gets only).

Payloads are encrypted; the index contains opaque keys and timestamps only.
The user's subtree is owned by the existing account erasure path. No new query
or index is needed. Historical payloads retain idempotency after index eviction.

**`MAX_SIGNALS`** = `128`

**`RETENTION`** = `timedelta(days=7)`

**`EVIDENCE_SAMPLE_PERCENT`** = `5.0`

**`_EVIDENCE_SAMPLE_SALT`** = `'episode_boundaries_mode:shadow'`


## class `BoundaryCapacityError(ValueError)`

## Functions

### `signal_id(signal: BoundarySignal) -> str`

### `record(uid: str, signals: list[BoundarySignal], *, firestore_client: Any = None, allow_reschedule: bool = True) -> int`

### `record_context(uid: str, signal: BoundarySignal, *, firestore_client: Any = None, allow_reschedule: bool = False) -> None`

Ingest an unchanged row context at most once per minute.

### `windows(uid: str, *, firestore_client: Any = None) -> dict[str, dict]`

### `load(uid: str, keys: list[str], *, firestore_client: Any = None) -> list[BoundarySignal]`

## Internal functions

### `_sampled(uid: str) -> bool`

### `_refs(uid: str, client: Any)`
