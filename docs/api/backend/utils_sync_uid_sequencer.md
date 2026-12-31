# `utils.sync.uid_sequencer`

<small>`utils/sync/uid_sequencer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/uid_sequencer.py)</small>

Dispatch and reconcile accepted backfill jobs without occupying idle workers.

**`MAX_EXPIRED_RETIREMENTS`** = `50`

**`EXPIRED_RETIRED`** = `Counter('sync_backfill_expired_retired', 'Expired backfill entries retired without dispatch', ['source'])`


## class `_RetirementOutcome(Enum)` *(internal)*

- **`RETIRED`** = `'retired'`
- **`KEY_PRESENT`** = `'key_present'`
- **`REFUSED`** = `'refused'`
- **`LOCK_HELD`** = `'lock_held'`

## class `_ClaimProgress` *(internal)*

Decorators: `dataclass`

- **`retired`** = `int`
- **`needs_wake`** = `bool`

## Functions

### `retire_expired_enabled() -> bool`

### `production_stage() -> bool`

Pure runtime identity check for async route guards.

### `production_fence_mode() -> SyncLedgerFenceMode | None`

Read the sync fence only for the production delivery path.

### `foreign_delivery(payload: Any) -> bool`

ACK non-prod sequenced and legacy backfill tasks before shared state access.

### `enabled() -> bool`

Pure rollout read, safe on async admission/worker request paths.

### `kick(uid: str, *, retire_limit: int = MAX_EXPIRED_RETIREMENTS, progress: _ClaimProgress | None = None) -> bool`

Select one pending job and enqueue it; a persisted reservation survives uncertainty.

### `reconcile_uid(uid: str, owner: dict[str, Any], *, now: datetime | None = None, retire_limit: int = MAX_EXPIRED_RETIREMENTS, progress: _ClaimProgress | None = None) -> str`

### `sweep(*, limit: int = 100) -> dict[str, int]`

One bounded Scheduler tick; each UID is independent and transaction-fenced.

## Internal functions

### `_retire_expired(uid: str, job_id: str, *, epoch: int | None = None, allow_active_owner: bool = False) -> _RetirementOutcome`

### `_claim_next(uid: str, *, retire_limit: int = MAX_EXPIRED_RETIREMENTS, progress: _ClaimProgress | None = None) -> dict[str, Any] | None`

### `_dispatch(claim: dict[str, Any]) -> None`

### `_enqueue_wake(uid: str, uid_hash: str, deadline: int) -> None`

### `_converge_capped_ledger_completion(*, job_id: str, uid: Any, content_id: Any, run_lock_token: str) -> Any`

Resolve a capped fenced job's durable content ledger before failure.

Budget cancellation can land after a detached pipeline leaf has durably
completed the content ledger but before the matching Redis terminal
write; failing such a job unconditionally would dead-letter transcription
whose side effects already committed. ``bind_or_converge_sync_ledger_completion``
converges exactly that ordering (it is the same helper the final-attempt
exception path uses). Kept as a named wrapper over the module-scope
import from ``utils.sync.ledger_completion`` — the lightweight top-level
seam that keeps this module importable without the pipeline's heavy
dependency graph; tests monkeypatch this wrapper directly.

### `_finalize_abandoned_budget_chain_job(uid: str, job_id: str, epoch: int, *, now: datetime | None = None, failure_message: str = 'sync budget deferral chain exhausted the attempt contract', reason_code: str = 'sync_budget_chain_exhausted') -> bool`

Terminalize a capped dispatch or budget chain conservatively.

Sequenced jobs are excluded from stale polling, so the sweep must assure
terminal state and cleanup before releasing their owner. Both queued and
processing jobs can be abandoned before the handler publishes a result.

The handoff is fenced by *acquiring* the run lock atomically rather than
checking it and writing later: a final replacement that acquires between
the check and the terminal write would be racing an unfenced
``mark_job_failed``, and treating a live nonterminal writer as a
successful handoff releases the owner while the old attempt still runs —
if that attempt then times out it returns 409 without terminalizing and
no owner remains to recover the job. An unacquirable lock therefore
retains the owner (the next sweep re-checks); the lock's own holder keeps
the right to its terminal write or deferral.

Returns whether the terminal state is assured: ``True`` once the job is
failed, converged to a durably completed result, was already terminal, or
vanished (its own expiry owns recovery); ``False`` when the owner must be
retained — a still-live deferred marker (the final scheduled replacement
has not run yet), a lock another writer holds, an owner whose lease a
final replacement renewed after the sweeper's expired read, or a
transient Redis read/write failure — which the caller must retry before
releasing the owner, because after the release no sweep retains an
identity for this job and a skipped handoff would strand the accepted
job and its durable claim until the TTL.

### `_cleanup_capped_chain_job_side_effects(job: dict, *, release_claim: bool) -> bool`

Release a capped chain's per-UID slot and durable content claim.

The terminal branch of a redelivery performs this exact-job cleanup for
every terminal transition, but the capped chain's handoff releases the
sequencer owner with no later terminal poll — sequenced jobs are exempt
from stale polling and the task's attempt contract is spent — so nothing
else runs it: the backfill slot would hold the UID's lane for its ~2-day
TTL and re-uploading the same content would deflect off the ledger claim
until its 45-day TTL. Every step is idempotent (compare-and-delete
semantics against the exact job), so a partially completed cleanup
retries safely on the next sweep; ``False`` keeps the owner on the books
for exactly that retry. ``release_claim`` carries the settled status
decision — a completed content's claim deliberately persists as the
re-upload dedupe, mirroring the redelivery branches. A job dict without
a uid has no exact identity to clean (corrupt read): nothing to do.
