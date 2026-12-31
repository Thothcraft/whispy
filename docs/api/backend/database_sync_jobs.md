# `database.sync_jobs`

<small>`database/sync_jobs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_jobs.py)</small>

Redis-backed sync job storage for v2 async sync-local-files.

Jobs are ephemeral — they exist only long enough for the app to reconcile
results. Redis is the right store: no Firestore costs, automatic TTL cleanup.

Key format: sync_job:{job_id}
TTL: 24 hours (refreshed on each update), with opt-in shorter retention for
successful results and metric-only deduplication. See the runtime getters.

The TTL governs how long a finished job's result stays queryable. The client
uploads audio, marks the recording "uploaded", and reconciles it against this
job_id later. A 24h window covers the common "open the app about once a day"
pattern, so the app can learn a job already succeeded and just fetch the
conversation ids instead of re-uploading and re-transcribing the audio.

This is an efficiency window, NOT a correctness mechanism: the client keeps
the local audio file until the job is confirmed synced, so an expired/unknown
job always falls back to a safe re-upload (server dedups by segment timestamp).

Do NOT conflate with STALE_THRESHOLD_SECONDS below — that is a separate
in-flight processing-liveness guard and must stay short.

**`JOB_KEY_PREFIX`** = `'sync_job:'`

**`JOB_TTL_SECONDS`** = `86400`

**`COMPLETED_TTL_ENV`** = `'SYNC_JOB_COMPLETED_TTL_SECONDS'`

**`METRIC_ONCE_TTL_ENV`** = `'SYNC_JOB_METRIC_ONCE_TTL_SECONDS'`

**`STALE_THRESHOLD_SECONDS`** = `600`

**`QUEUED_DISPATCH_STALE_SECONDS`** = `1800`

**`TERMINAL_STATUSES`** = `('completed', 'partial_failure', 'failed')`

**`_SYNC_JOB_OUTCOMES`** = `('success', 'expected_silence', 'empty_unexpected', 'timeout', 'upstream_error', 'config_error', 'invalid_input', 'super`

**`_SYNC_LANES`** = `('fresh', 'backfill')`

**`_SYNC_PROVIDERS`** = `('deepgram', 'modulate', 'parakeet')`

**`_SYNC_MODELS`** = `('nova-3', 'velma-2', 'parakeet')`

**`_SYNC_DISPATCH_MODES`** = `('inline', 'cloud_tasks', 'sequenced')`

**`SYNC_LEDGER_FENCE_MODE_ENV`** = `'SYNC_LEDGER_FENCE_MODE'`

**`RUN_LOCK_KEY_PREFIX`** = `'sync_job_lock:'`

**`RUN_LOCK_EPOCH_KEY_PREFIX`** = `'sync_job_lock_epoch:'`

**`RUN_LOCK_TTL_SECONDS`** = `1800`

**`RUN_LOCK_HEARTBEAT_SECONDS`** = `300`

**`RUN_LOCK_RENEWAL_SAFETY_SECONDS`** = `RUN_LOCK_HEARTBEAT_SECONDS`

**`PROCESSED_SEGMENTS_KEY_PREFIX`** = `'sync_job_segments:'`

**`ONCE_KEY_PREFIX`** = `'sync_job_once:'`

**`_TERMINAL_RESULT_FIELDS`** = `frozenset(('new_memories', 'updated_memories', 'failed_segments', 'total_segments', 'errors', 'repeat_failure_key', 'rep`

**`_LEGACY_JOB_MUTATION_MAX_RETRIES`** = `3`

**`_LEGACY_JOB_MUTATION_SCRIPT`** = `"\nlocal raw_job = redis.call('get', KEYS[1])\nif raw_job == false then\n    return {'missing_job'}\nend\nif raw_job ~= `

**`_FENCED_JOB_MUTATION_MAX_RETRIES`** = `3`

**`_FENCED_JOB_MUTATION_SCRIPT`** = `"\nlocal owner = redis.call('get', KEYS[1])\nif owner == false then\n    return {'missing_owner'}\nend\nif owner ~= ARGV`

**`_ACQUIRE_LOCK_WITH_EPOCH_SCRIPT`** = `"\nif redis.call('get', KEYS[1]) ~= false then\n    return {0}\nend\nlocal epoch = redis.call('incr', KEYS[2])\nlocal to`

**`_RELEASE_LOCK_SCRIPT`** = `"\nif redis.call('get', KEYS[1]) == ARGV[1] then\n    return redis.call('del', KEYS[1])\nend\nreturn 0\n"`

**`_RENEW_LOCK_SCRIPT`** = `"\nif redis.call('get', KEYS[1]) == ARGV[1] then\n    return redis.call('expire', KEYS[1], ARGV[2])\nend\nreturn 0\n"`

**`_FENCED_ADD_PROCESSED_SEGMENT_SCRIPT`** = `"\nlocal owner = redis.call('get', KEYS[1])\nif owner == false then\n    return {'missing_owner'}\nend\nif owner ~= ARGV`


## class `FencedSyncJobMutationOutcome(str, Enum)`

Result of a run-token-fenced Redis job mutation.

- **`APPLIED`** = `'applied'`
- **`CONFLICT`** = `'conflict'`
- **`MISSING_OWNER`** = `'missing_owner'`
- **`STALE_OWNER`** = `'stale_owner'`
- **`MISSING_JOB`** = `'missing_job'`
- **`INVALID_JOB`** = `'invalid_job'`
- **`INVALID_STATE`** = `'invalid_state'`

## class `SyncLedgerFenceMode(str, Enum)`

Rollout mode for the epoch-aware sync ledger protocol.

``legacy`` deliberately uses the pre-fence worker protocol while mixed
revisions can still exist. ``standby`` is the hard cutover barrier: no
sync admission or task work may start. ``active`` is safe only after the
cutover workflow has retired all old revisions.

- **`LEGACY`** = `'legacy'`
- **`STANDBY`** = `'standby'`
- **`ACTIVE`** = `'active'`

## class `FencedSyncJobMutation`

The result of changing a job while holding its current run token.

Callers must treat every non-``APPLIED`` result as no ownership proof: no
terminal side effects, claim release, cleanup, or retry-material deletion
may follow it.

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `FencedSyncJobMutationOutcome`
- **`job`** = `Optional[Dict[str, Any]]`
- **`raw_job`** = `Optional[str]`

### `applied(self) -> bool`

`@property`

## Functions

### `get_sync_ledger_fence_mode() -> SyncLedgerFenceMode`

Return the bounded rollout mode, failing closed on invalid config.

### `sync_job_uses_ledger_fence(job: Dict[str, Any]) -> bool`

Whether this persisted job was admitted after the active cutover.

### `create_sync_job(uid: str, total_files: int, total_segments: int, job_id: Optional[str] = None, *, lane: str = 'fresh', capture_time_trust: str = 'legacy', recording_age_seconds: Optional[int] = None, content_id: Optional[str] = None, dispatch_mode: str = 'inline', ledger_fence_mode: str = SyncLedgerFenceMode.LEGACY.value, recording_ids: list[str] | None = None, target_conversation_id: str | None = None, policy = None) -> Dict[str, Any]`

Create a new sync job and store in Redis. Returns the job dict.

### `delete_sync_job(job_id: str) -> None`

### `get_sync_job(job_id: str) -> Optional[Dict[str, Any]]`

Read a sync job without acquiring terminal-write authority.

An old progress timestamp is not proof that the run lease has expired.
The authenticated status route owns stale Cloud Tasks recovery: acquire
the run lease, re-read, then use the fenced finalizer. Inline work owns
its own terminal transition, including executor leaves still in flight.

### `load_sync_job_policy(job_id: str, *, policy = None) -> Optional[Dict[str, Any]]`

Admission-only policy repair; status, worker and projection reads stay pure.

An admitting caller may supply an already recorded admission part or
resolve once here. Non-admission roles do not call this mutating helper.

### `is_sync_job_stale(job: Dict[str, Any], *, now: Optional[float] = None) -> bool`

Return whether a 'processing' job has gone silent past the stale bound.

A read must never publish a terminal failure: callers first acquire the
per-job run lease, re-read, then finalize/release retry material.

Queued inline jobs are never stale — their coordinator is the request
itself, and a saturated pool must not fail them (#7469). A queued
cloud_tasks job is different: its named task is the only thing that will
ever start it, and a lost task (enqueue_uncertain, queue purge) leaves the
job 'queued' until JOB_TTL expiry with the client polling the whole time
(#10033) — so it goes stale after QUEUED_DISPATCH_STALE_SECONDS. Only a
job no attempt ever started qualifies: a worker re-queuing between Cloud
Tasks retries (mark_job_queued_for_retry) sets ``attempt``/``started_at``,
and that pending retry must never be flipped terminal by a poll, however
long its backoff — unless an overdue ``deferred_until`` marker proves the
budget-deferral chain already consumed the whole attempt contract, in
which case no queue retry is coming and the marker's horizon is the
recovery bound.

### `sync_job_key_exists(job_id: str) -> bool`

Raw existence proof: corrupt JSON is present; Redis failures propagate.

### `sync_job_run_lock_present(job_id: str) -> bool`

Conservatively refuse a replacement dispatch while a worker still owns its run lock.

### `update_sync_job(job_id: str, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]`

Atomically update a legacy job without resurrecting a terminal state.

Mixed revisions cannot share the epoch-aware protocol: an old binary can
only understand the historical tokenless job document. New binaries still
make those writes monotone with a raw JSON compare-and-set. If a competing
worker terminalizes first, this path returns ``None`` rather than changing
a truthful ``failed``/``partial_failure`` result back to ``completed`` or
``queued``. The later protected cutover retires blind old-binary writes
before epoch fencing is enabled.

### `fenced_update_sync_job(job_id: str, run_lock_token: str, updates: Dict[str, Any], *, now: Optional[float] = None, allowed_current_statuses: Optional[Set[str]] = None) -> FencedSyncJobMutation`

Atomically apply ``updates`` only while ``run_lock_token`` still owns a job.

Python owns JSON parsing/merging so it can preserve array-vs-object shapes.
The Lua boundary only compares the current run token and exact raw job JSON
before atomically replacing it and refreshing the normal job retention TTL.
A concurrent write causes a bounded Python rebase; a stale/missing owner is
deliberately observable rather than collapsed into a missing job, so callers
can stop before publishing durable side effects for a worker that lost its
lease. ``allowed_current_statuses`` is evaluated immediately before the
raw-JSON CAS. Because the Lua script requires the exact raw JSON read by
Python, a concurrent state change conflicts and re-evaluates this guard
without parsing JSON in Lua (which would corrupt empty arrays).

### `fenced_mark_job_processing(job_id: str, run_lock_token: str, *, now: Optional[float] = None) -> FencedSyncJobMutation`

Transition a job to processing only while its worker still owns it.

### `mark_job_processing(job_id: str) -> Optional[Dict[str, Any]]`

Transition job from queued to processing.

### `finalize_sync_job(job_id: str, result: Dict[str, Any], *, attempt_ref: Optional[str] = None, failure_phase: Optional[str] = None, failure_class: Optional[str] = None, failure_subtype: Optional[str] = None) -> Optional[Dict[str, Any]]`

Finalize a sync job with a truthful terminal status.

``completed`` is reserved for batches where every speech-eligible segment
succeeded (including the valid zero-segment result produced when VAD finds
no speech). Any segment failure keeps the job visibly retryable as either
``partial_failure`` or ``failed``.

The diagnostic kwargs are logging-only: they join the terminal log line to
the worker attempt and first-failure phase/class/subtype but are never
written into the stored result or returned document.

### `fenced_finalize_sync_job(job_id: str, run_lock_token: str, result: Dict[str, Any], *, now: Optional[float] = None, attempt_ref: Optional[str] = None, failure_phase: Optional[str] = None, failure_class: Optional[str] = None, failure_subtype: Optional[str] = None) -> FencedSyncJobMutation`

Publish ordinary worker terminal work only from the processing state.

### `fenced_finalize_sync_job_from_durable_ledger(job_id: str, run_lock_token: str, result: Dict[str, Any], *, now: Optional[float] = None, attempt_ref: Optional[str] = None, failure_phase: Optional[str] = None, failure_class: Optional[str] = None, failure_subtype: Optional[str] = None) -> FencedSyncJobMutation`

Converge a validated content-ledger completion after a task retry.

The caller must already have a current run-lock and a valid completed
ledger result. Unlike normal worker finalization, its Redis job may have
been deliberately reset to ``queued`` before Cloud Tasks redelivered it.

### `mark_job_completed(job_id: str, result: Dict[str, Any]) -> Optional[Dict[str, Any]]`

Compatibility alias for callers not yet migrated to ``finalize_sync_job``.

### `mark_job_failed(job_id: str, error: str, *, reason_code: Optional[str] = None, retry_after: Optional[int] = None) -> Optional[Dict[str, Any]]`

Mark job as failed with error message.

### `fenced_mark_job_failed(job_id: str, run_lock_token: str, error: str, *, reason_code: Optional[str] = None, retry_after: Optional[int] = None, now: Optional[float] = None) -> FencedSyncJobMutation`

Publish an explicit failure only while the caller retains the run lock.

### `mark_job_queued_for_retry(job_id: str, attempt: int, error: str) -> Optional[Dict[str, Any]]`

Reset a job to 'queued' before a Cloud Tasks retry.

Queued jobs are exempt from stale finalization, so app polling during a
retry backoff cannot flip a pending Cloud Tasks retry to terminal failed.

### `fenced_mark_job_queued_for_retry(job_id: str, run_lock_token: str, attempt: int, error: str, *, now: Optional[float] = None) -> FencedSyncJobMutation`

Return a job to the Cloud Tasks queue only while its owner is current.

### `get_sync_job_run_lock_epoch(token: str) -> int`

Extract the monotonic lease epoch from an opaque run-lock token.

Plain UUID tokens are a bounded pre-rollout compatibility case. They map to
epoch zero, so the first epoch-aware replacement always supersedes them in
the Firestore ledger fence.

### `try_acquire_job_run_lock(job_id: str, lease_seconds: int = RUN_LOCK_TTL_SECONDS) -> Optional[str]`

Acquire a generic compare-delete run lock, or return ``None`` if held.

Audio merge and account-deletion tasks share this primitive but do not have
a Firestore sync-content ledger, so they deliberately do not allocate a
durable lease epoch.

### `try_acquire_sync_job_run_lock(job_id: str) -> Optional[str]`

Acquire a sync job run lock with a monotonically increasing token.

The epoch counter intentionally has no expiry: a ledger entry can outlive
the Redis lock, so resetting an epoch while that entry remains would allow
a delayed old bind to win a durable ownership race. Existing callers keep
using the opaque token for renew/release/fenced job mutations.

### `delete_sync_job_run_lock_epoch(job_id: str) -> None`

Retire a sync epoch only after its durable ledger becomes terminal/retryable.

Do not call this when releasing a live lock or resetting a Cloud Tasks
retry: a delayed executor may still resume and needs the next owner to have
a greater epoch. Normal terminal/retired-claim paths clean it up; crashes
leave a harmless counter rather than ever resetting a live generation.

### `renew_job_run_lock(job_id: str, token: str, lease_seconds: int = RUN_LOCK_TTL_SECONDS) -> bool`

Renew a run lease only when *token* still owns it.

Redis errors deliberately propagate: a caller must distinguish an
unavailable lease store from a successful renewal, and must never extend a
possibly stolen lock with an unconditional ``EXPIRE``.

### `release_job_run_lock(job_id: str, token: str) -> None`

Release the run lock if we still own it (compare-and-delete).

Best-effort: on Redis failure the lock simply expires via its TTL and a
duplicate delivery in the meantime gets 409-retried.

### `release_job_run_lock_strict(job_id: str, token: str) -> bool`

Confirmed compare-and-delete for callers that must prove the release.

Unlike :func:`release_job_run_lock` the EVAL's result is returned and
Redis errors propagate: ``True`` only when this token's lock key was
actually deleted. A caller that hands a redelivery a retry-only
obligation must not report success while the lock silently survives to
its TTL — every queue retry would then deflect off a 409 the caller
believed impossible.

### `add_processed_segment(job_id: str, segment_path: str) -> None`

Record a segment as fully processed (conversation written) for this job.

Lets a Cloud Tasks retry skip segments that already landed. Best-effort:
on failure the retry falls back to the timestamp-based segment dedup.

### `add_processed_segment_if_run_owner(job_id: str, run_lock_token: str, segment_path: str) -> FencedSyncJobMutation`

Record a processed segment only while the task still owns its run.

Unlike the legacy best-effort ledger helper, callers must treat every
non-applied result as an ownership loss and avoid marking retry material as
complete. The owner comparison, ``SADD``, and retention refresh share one
Redis script so a resumed stale worker cannot poison a newer retry's skip
ledger.

### `get_processed_segments(job_id: str) -> Set[str]`

Return segment paths already processed for this job.

### `was_marked_once(job_id: str, tag: str) -> bool`

Read side of try_mark_once; strict bool, fails closed on Redis error.

A read drives decisions (the sync empty-success guard), not idempotent
side effects, so an unreadable marker reports absent instead of assuming
the side effect already ran.

### `try_mark_once(job_id: str, tag: str) -> bool`

SETNX guard so per-job side effects (fair-use metering, usage recording)
run at most once across Cloud Tasks retries.

Fails OPEN (returns True on Redis error) to match the metering functions'
own fail-open posture — better to occasionally double-count than to
silently never count.

### `pending_sync_jobs(uid: str, *, listed_conversation_ids: set[str] | None = None) -> list[dict[str, Any]]`

Read at most 100 owner-indexed Redis jobs, without scanning global keys.

## Internal functions

### `_key(key: str) -> str`

Keep prod's existing job and run-lease keys; isolate shared Redis in dev.

### `_retention_seconds(env_name: str) -> int`

Land dark; bad or out-of-range config preserves today's 24h retention.

Only allow reductions with a minimum one-hour recovery/observability
window. Read at the write boundary so tests and runtime configuration do
not depend on import order. Never print the environment value.

### `_job_retention_seconds(job: Dict[str, Any]) -> int`

### `_pin_legacy_job_policy(job_id: str, job: Dict[str, Any], raw: str, *, policy = None) -> Optional[Dict[str, Any]]`

CAS an old job's first policy without losing progress or resetting TTL.

### `_as_redis_text(value: Any) -> str`

### `_backfill_dead_letter_pending(job_id: str, job: Optional[Dict[str, Any]], reason_code: Any) -> None`

Write the durable pending record before a backfill terminal Redis publish.

A Firestore failure must propagate: terminalizing Redis without the
durable record is worse than retrying the publish.

### `_backfill_dead_letter_confirmed(job_id: str, job: Optional[Dict[str, Any]]) -> None`

Confirm the pending record after a winning backfill terminal CAS.

### `_compact_terminal_job(job: Dict[str, Any]) -> None`

Discard retry-only state after a terminal transition, preserving poll JSON.

Keep ownership/content/dispatch/fence metadata: terminal readers still use
it to retire durable claims and release per-user slots. Telemetry uses the
original result passed to the finalizer, not this stored projection.

### `_cleanup_terminal_segments(job_id: str, job: Optional[Dict[str, Any]]) -> None`

Only a winning terminal CAS authorizes removal of retry checkpoints.

### `_decode_legacy_job_mutation(response: Any) -> FencedSyncJobMutation`

Decode a raw-CAS response used by the pre-fence compatibility path.

### `_decode_fenced_mutation(response: Any) -> FencedSyncJobMutation`

### `_decode_fence_only_mutation(response: Any) -> FencedSyncJobMutation`

Decode an ownership check whose successful operation has no job JSON.

### `_sync_job_finalization_updates(result: Dict[str, Any], *, completed_at: float) -> tuple[str, int, int, Dict[str, Any]]`

Build the one terminal-state patch shared by fenced and legacy callers.

### `_log_sync_job_finalized(*, finalized: Dict[str, Any], result: Dict[str, Any], status: str, total: int, failed: int, job_id: Optional[str] = None, attempt_ref: Optional[str] = None, failure_phase: Optional[str] = None, failure_class: Optional[str] = None, failure_subtype: Optional[str] = None) -> None`

### `_fenced_finalize_sync_job(job_id: str, run_lock_token: str, result: Dict[str, Any], *, now: Optional[float] = None, allowed_current_statuses: Set[str], attempt_ref: Optional[str] = None, failure_phase: Optional[str] = None, failure_class: Optional[str] = None, failure_subtype: Optional[str] = None) -> FencedSyncJobMutation`

Publish a terminal result only while the caller retains the run lock.

Durable terminal side effects must follow only when the returned mutation
is :attr:`FencedSyncJobMutation.applied`; a stale worker must leave the
newer owner's status and retry material untouched.
