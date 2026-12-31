# `services.conversation_finalization`

<small>`services/conversation_finalization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/conversation_finalization.py)</small>

Durable dispatch and recovery for listen conversation finalization.

The Firestore job is the source of truth.  Cloud Tasks wakes a worker for
platform-key conversations; it is never allowed to carry content or BYOK
credentials.  BYOK jobs remain explicitly blocked until a live request again
presents its request-scoped keys.

**`REPLAY_OLDEST_OVERDUE_AGE`** = `Gauge('listen_finalization_replay_oldest_overdue_age_seconds', 'Age of the oldest overdue replay obligation; aggregate r`

**`REPLAY_OUTCOMES`** = `Counter('listen_finalization_replay_outcomes_total', 'Finalization replay outcomes', ['outcome'])`

**`REPLAY_OUTCOME_METRICS`** = `{'requeued': REPLAY_OUTCOMES.labels(outcome='requeued'), 'skipped': REPLAY_OUTCOMES.labels(outcome='skipped'), 'enqueue_`

**`SMART_MERGE_INCOMPLETE_CODES`** = `frozenset({'donor_receipt_revision_changed', 'refresh_lease_busy', 'survivor_changed_before_refresh', 'refresh_not_persi`


## Functions

### `reconcile_stale_in_progress_conversations(*, firestore_client: Any = None) -> dict[str, Any]`

Admit stale content-bearing ``in_progress`` rows to durable finalization.

This is the always-on owner for the recovery primitive otherwise exposed by
the optional conversation-selfheal job. It deliberately reuses that
primitive's bounded scan, persisted CAS cursor, SERVER_RECOVERY admission
fences, per-tick cap, and next-tick verification. Capture-wedge notification
work remains owned by the dedicated job and is skipped here.

### `reconcile_listen_finalization_jobs(limit: int | None = None, *, firestore_client: Any = None) -> dict[str, int | float]`

Replay stale queued/leased platform-key jobs and publish backlog signals.

### `reconcile_stale_processing_conversations(limit: int = 100, *, firestore_client: Any = None) -> dict[str, int]`

Close processing conversations stranded without an active durable owner.

The durable replay sweep (``reconcile_listen_finalization_jobs``) only covers
nonterminal finalization jobs. A bare-`processing` row admitted by the
synchronous legacy route (or a server/merge create) and then lost to a hard
crash has no job, so it is never replayed and the recording never resolves.
Rows bound to a terminal job are also orphans: the sweep checks that job
again inside the completion transaction before ending the lifecycle.

Eligibility is bounded by the authoritative, server-owned admission fence
``processing_admitted_at`` (never caller-controlled ``created_at``), so a live
synchronous run whose admission is still under the conservative threshold can
never be terminalized. A legacy row predating the fence is migrated by
stamping the fence and deferred to a later sweep rather than completed on
sight. Each aged orphan is driven through the truthful terminal ownership CAS
(``complete_orphan_conversation``): a row already completed, discarded,
superseded by a newer generation, or since bound to an active durable job is fenced
out, so the orphan reaches exactly one terminal and its recording stays
retrievable. Re-enrichment is a separate follow-up; this safety net only ends
the stuck lifecycle. It needs no durable dispatch, so it runs in every
deployment mode.

Eventual discovery is guaranteed by a persisted, rotated sweep cursor: each
periodic invocation resumes a bounded window from the cursor and wraps to the
top once the collection is exhausted, so a stable excluded prefix larger than
the per-invocation bound cannot permanently hide a later orphan.

Outcomes are recorded on ``LISTEN_FINALIZATION_STALE_PROCESSING_RECONCILIATIONS_TOTAL``
(privacy-safe: aggregate counts only, no user identifiers in success logs).
Unexpected per-row failures are counted as ``error``; an expected CAS fencing
(the row moved on) is ``skipped``.

### `is_byok_abandonment_sweep_enabled() -> bool`

Gate the BYOK abandonment sweep; on by default.

A resumed BYOK job is reachable by no consumer -- the Cloud Tasks worker
refuses ``requires_byok`` and the reconciler filters on a
``reconcile_after_at`` those paths delete -- so leaving the sweep off does
not hold the row in a recoverable state, it only defers its disposition
while the conversation stays in ``processing``. There is also no
environment that can rehearse it: dev holds zero BYOK jobs, so shipping
this dark would buy delay rather than evidence. The bounded age in
``get_byok_abandoned_after`` is the real safety control; this switch exists
to stop the sweep, not to stage it.

### `reconcile_abandoned_byok_finalization_jobs(limit: int = 100, *, firestore_client: Any = None) -> dict[str, int]`

Give stranded BYOK finalization jobs an owner and a truthful terminal.

Prompt reclaim returns lost live-session ownership to ``blocked_byok`` so a
reconnect can resume it. Waiting is bounded: this sweep covers queued,
leased (without a live lease), and blocked_byok jobs whose last live activity
exceeds ``get_byok_abandoned_after()``. Reclaim does not refresh that age.

This sweep is **disposition and visibility only**. It never replays a BYOK
finalization or substitutes platform credentials. Eligible jobs become
``dead_letter`` with the distinct ``byok_session_abandoned`` failure code;
a still-bound ``processing`` conversation closes in the same transaction.
Reconnect or claim changes to status, epoch, or activity fence stale scans.

Work is bounded per invocation (fixed page size, capped scan) and eventual
coverage comes from a persisted, rotated CAS cursor, exactly like the stale
bare-``processing`` sweep. Terminal transitions move the projection shard
deltas, so the metric source of truth stays correct.

### `final_attempt_failed(job_id: str, dispatch_generation: int, lease_epoch: int, retry_count: int, *, failure_code: str = 'final_attempt_failed', firestore_client: Any = None) -> str`

Requeue-or-dead-letter one attempt-budget exhaustion.

Returns ``'requeued'`` (the job's single delayed budget requeue was
granted; the row is parked, not enqueued), ``'dead_letter'`` (terminal
committed), or ``'conflict'`` (this caller lost the fence; the durable
owner converges). The conversation-row code vocabulary is preserved
exactly: smart-merge incompletes fold back onto ``processing_failed`` and
the coarse ``invalid_job``/``worker_failed`` causes keep the
``final_attempt_failed`` they effectively write today.

### `get_listen_finalization_tasks_max_attempts_for_worker() -> int`

## Internal functions

### `_skip_capture_wedge(**_: Any) -> dict[str, int]`

The API reconciler owns conversation GC, not user-notification nudges.

### `_reconcile_quiet_candidate(candidate: dict[str, Any], *, firestore_client: Any = None) -> str`

One independent transaction/admission chain; no shared executor children.

### `_record_byok_abandonment_journey(job: dict[str, Any]) -> None`

Terminalize the journey for a job that will never be attempted again.

### `_normalize_dead_letter_cause(cause: str) -> str`

Map any live failure code onto the closed counter/log cause vocabulary.

### `_terminal_failure_row_code(failure_code: str) -> str`

Preserve the conversation retry vocabulary for every terminal owner.

### `_emit_dead_letter_observability(job_id: str, job: Mapping[str, Any] | None, *, cause: str, budget_requeues: int, dispatch_generation: int | None, source: str) -> None`

One log line and one bounded counter child per terminal dead-letter.

Cause values come only from the closed set (no ids, no exception text);
a non-member live code maps to ``'unknown'``. Runs solely after a terminal
transaction committed, so the line and the counter fire once per job.

### `_record_dead_letter(job_id: str, *, firestore_client: Any = None, job: dict[str, Any] | None = None) -> None`

Post-commit effects shared by worker failures and exhausted replays.

``job`` carries a caller's lookup when one already ran, so a single fetch
serves the terminal metrics, the observability line and the index sync.

### `_publish_job_metrics(*, firestore_client: Any = None) -> None`
