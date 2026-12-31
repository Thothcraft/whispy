# `database.dream_store`

<small>`database/dream_store.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/dream_store.py)</small>

Transactional Dream admission and conservative stale-lease settlement.

Abandoned workers retain their reservation and pending dirty versions. New
admission and reclamation share one transaction, fenced by the current run_id.

**`POISON_FAILURE_LIMIT`** = `3`

**`DIRTY_INSPECTION_LIMIT`** = `32`

**`UNAVAILABLE_FAILURE_LIMIT`** = `3`

**`DIRTY_LIMIT`** = `500`

**`WRITE_CHUNK`** = `400`

**`EPOCH`** = `datetime(1970, 1, 1, tzinfo=timezone.utc)`


## class `AdmissionDenied(Exception)`

### `__init__(self, reason)`

## Functions

### `client(firestore_client = None)`

### `state_ref(database, uid)`

### `spend_ref(database, uid, day)`

Per-user UTC-day accounting, shared only by that user's passes and hosts.

### `global_spend_ref(database, uid, day, *, shards = 64, shard = None)`

### `lease_global_ref(database, uid, lease)`

### `lease_spend_ref(database, uid, lease)`

### `dirty_id(collection, key)`

### `mark_dirty(uid, refs, *, canary = False, firestore_client = None)`

### `dirty_count(uid, *, transaction = None, firestore_client = None)`

### `dirty_refs(uid, *, limit = DIRTY_LIMIT, newest = True, transaction = None, firestore_client = None)`

### `trim_dirty(uid, *, firestore_client = None)`

### `acquire(uid, caps: Caps, *, rng = None, trigger = 'schedule', canary = False, now = None, firestore_client = None, reclaim_sink: dict[str, Any] | None = None, denial_sink: dict[str, Any] | None = None, skip_idle = False)`

Return admission and publish count-only reclaim details after commit, even on denial.

``denial_sink['reason']`` names why a scheduled owner was not admitted.
``skip_idle`` (the idle-skip lever) denies a scheduled hunt with no dirty
work and parks the owner: the due row is deleted, and the next product
write re-enqueues it through ``mark_dirty``.

### `park_if_idle(uid, *, firestore_client = None)`

Idle-skip lever: drop the due row when no dirty work is queued; True when parked.

The state read is the conflict fence: every mark_dirty batch writes the
state doc (score increment), so a concurrent write aborts and retries this
transaction; an aggregation count alone carries no document identity.
A positive score also keeps the owner queued, matching discovery's rule.

### `assert_lease(uid, run_id, *, firestore_client = None)`

### `finish(uid, lease, report, *, success, consumed = (), deferred = (), unavailable = (), release = True, refund = False, count_failure = False, reviewed = (), seeded = (), cleanup_cursor = None, now = None, firestore_client = None, park_when_idle = False)`

### `own_runs(uid, *, limit = 10, firestore_client = None)`

### `own_run(uid, run_id, *, firestore_client = None)`

### `own_state(uid, *, firestore_client = None)`

### `vocabulary(uid, *, firestore_client = None)`

### `demoted_types(uid, caps, *, firestore_client = None)`

### `reserve_questions(uid, run_id, requested, *, firestore_client = None)`

Three proposed questions per UTC day, sharing answer headroom with Review.

## Internal functions

### `_review_store()`

### `_abandoned_usage(abandoned)`

Receipt for a lease that died after one or more settled turns.

Numeric ``cost_usd`` is present only when every receipt is priced. Otherwise
the run keeps the conservative ``budget_charge_usd`` and omits a dollar cost.

### `_dry_hunts(data)`
