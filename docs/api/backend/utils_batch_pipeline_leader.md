# `utils.batch_pipeline.leader`

<small>`utils/batch_pipeline/leader.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/leader.py)</small>

Advisory single-owner lease for idempotent batch maintenance loops.

With several worker or serving replicas, timer loops such as lease recovery,
result-ready draining, artifact cleanup and quarantine discovery would otherwise
run once per replica per interval. Every one of those loops is already
idempotent and fenced by its own Firestore transactions, so this lease is a
cost and contention control only, never a correctness fence:

- One holder per role renews a TTL row in ``{namespace}_leases``. Another
  replica takes over only after the TTL lapses (crash, long GPU batch, drain).
- Each fresh acquisition mints a new token. Ownership is the row's holder
  identity: a live row naming this process is adopted with its stored token
  (so a lost commit acknowledgement heals next tick); a row naming another
  holder makes this process follow until that TTL lapses.
- Advisory lease-store errors fail open: the caller runs its loop exactly as it did
  before this lease existed. ``BATCH_PIPELINE_LEADER_LEASE_ENABLED=false`` does
  the same unconditionally.

The upload coalescing and projection outbox scan roles always elect, fail
closed on errors, and supply transactional token witnesses for scan progress.
Delivery and custody claims survive discovery takeover.

**`TABLE`** = `'leases'`

**`PUMP_RECOVERY`** = `'pump_recovery'`

**`SERVING_MAINTENANCE`** = `'serving_maintenance'`

**`QUEUE_METRICS`** = `'queue_metrics'`

**`TIMELINESS_METRICS`** = `'timeliness_metrics'`

**`PROJECTION_OUTBOX_SCAN`** = `'projection_outbox_scan'`

**`STRICT_ROLES`** = `frozenset({UPLOAD_COALESCING_SCAN, PROJECTION_OUTBOX_SCAN})`

**`TIMELINESS_LEASE_GRACE_SECONDS`** = `60.0`

**`ROLES`** = `STRICT_ROLES | {PUMP_RECOVERY, SERVING_MAINTENANCE, QUEUE_METRICS, TIMELINESS_METRICS}`

**`LEASE_EVENTS`** = `Counter('omi_batch_leader_lease_total', 'Lease checks by static role and outcome', ['role', 'outcome'])`


## class `LeaderLease`

### `__init__(self, store, role: str, *, ttl_seconds: float, holder: str | None = None, clock: Callable[[], float] = time.time)`

### `acquire(self) -> bool`

True when this replica should run the guarded loop this tick.

### `guard(self) -> LeaseGuard`

Immutable token for a strict scan, never the mutable next acquisition.

**Internal methods**

### `_acquire(self) -> bool`
