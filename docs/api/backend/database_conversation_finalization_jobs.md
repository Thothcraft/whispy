# `database.conversation_finalization_jobs`

<small>`database/conversation_finalization_jobs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_finalization_jobs.py)</small>

Firestore outbox and lease state for durable conversation finalization.

Cloud Tasks is deliberately only a wake-up mechanism.  The durable source of
truth is one Firestore job per ``(uid, conversation_id, finalization_revision)``.
No transcript, credential, request header, or raw exception is stored here.

**`CONVERSATIONS_COLLECTION`** = `'conversations'`

**`FINALIZATION_PROJECTION_COLLECTION`** = `'conversation_finalization_projection_shards'`

**`FINALIZATION_PROJECTION_GENERATION`** = `'terminal-outcomes-v1'`

**`FINALIZATION_PROJECTION_SHARD_COUNT`** = `16`

**`TERMINAL_JOB_STATUSES`** = `frozenset({'completed', 'dead_letter'})`

**`NONTERMINAL_JOB_STATUSES`** = `frozenset({'queued', 'leased', 'blocked_byok'})`

**`DEFAULT_LEASE_SECONDS`** = `1500`

**`DEFAULT_RECONCILE_STALE_SECONDS`** = `300`

**`OWNERSHIP_RECHECK_INTERVAL`** = `timedelta(hours=1)`

**`MAX_UNCLAIMED_REPLAY_DISPATCHES`** = `5`

**`SYNC_REVISION_QUIET_SECONDS`** = `30`

**`SYNC_REVISION_MAX_REDISPATCHES`** = `3`

**`SYNC_REVISION_MAX_WAIT_SECONDS`** = `600`

**`DEFAULT_ORPHAN_RECONCILE_STALE_SECONDS`** = `900`

**`DEFAULT_BYOK_ABANDONED_AFTER_SECONDS`** = `14 * 86400`

**`DEFAULT_BUDGET_REQUEUE_DELAY_SECONDS`** = `2700`

**`BYOK_ABANDONED_FAILURE_CODE`** = `'byok_session_abandoned'`

**`MEETING_RECEIPT_SCHEMA_VERSION`** = `1`

**`MEETING_RECEIPT_RECONCILE_AFTER`** = `timedelta(minutes=10)`

**`SERVER_BATCH_ARCHIVE_UNREADY`** = `'server_batch_archive_unready'`

**`NEVER_REQUEUE_CAUSES`** = `frozenset({'recovery_structure_unavailable', 'invalid_job', 'deterministic_processing_failed'})`

**`STALE_PROCESSING_SWEEP_STATE_COLLECTION`** = `'conversation_recovery_state'`

**`STALE_PROCESSING_SWEEP_STATE_DOC`** = `'stale_processing_sweep'`

**`MEETING_RECEIPT_SWEEP_STATE_DOC`** = `'meeting_receipt_backfill_sweep'`

**`BYOK_ABANDONMENT_SWEEP_STATE_DOC`** = `'byok_abandonment_sweep'`

**`IN_PROGRESS_CONTENT_SWEEP_STATE_DOC`** = `'in_progress_content_sweep'`

**`IN_PROGRESS_QUIET_SWEEP_STATE_DOC`** = `'in_progress_quiet_sweep'`

**`SELFHEAL_MAX_PENDING_VERIFICATIONS`** = `100`


## class `FinalizationIntent(TypedDict)`

- **`job_id`** = `str | None`
- **`status`** = `str`
- **`dispatch_generation`** = `int | None`
- **`requires_byok`** = `bool`
- **`fanout_key`** = `str | None`
- **`created`** = `bool`
- **`replay_dispatch_exhausted`** = `NotRequired[bool]`

## class `FinalizationAdmission(TypedDict)`

Pure lifecycle-service decision evaluated inside the outbox transaction.

- **`accepted`** = `bool`
- **`terminal`** = `bool`
- **`reason`** = `str`
- **`fanout_key`** = `str | None`

## class `FinalizationFanoutClaim(TypedDict)`

Ownership result for the durable external-integration fanout.

- **`status`** = `str`
- **`fanout_key`** = `str | None`

## class `ByokAbandonment(TypedDict)`

Terminal disposition of one stranded BYOK finalization job.

``status`` is ``abandoned`` only when this call committed the terminal;
``fenced`` means an expected ownership CAS loss and ``missing`` an absent
row.  ``conversation_outcome`` separates the two very different real shapes:
``closed`` (the bound conversation was still ``processing`` and this call
ended its lifecycle) from ``already_terminal`` / ``unbound`` / ``missing``
(the conversation was finalized by the inline pusher lane, or moved on, and
the job row was pure orphaned bookkeeping).

- **`status`** = `str`
- **`conversation_outcome`** = `str`

## class `FinalizationClaim(TypedDict)`

Result of a claim, including the per-claim ownership fence.

- **`status`** = `str`
- **`lease_epoch`** = `int | None`
- **`attempt_count`** = `int`
- **`created_at`** = `datetime | None`

## class `BackfillAdmissionFence(TypedDict)`

- **`expected_update_time`** = `datetime | None`
- **`backfill_run_id`** = `str | None`
- **`expected_session_revision`** = `str | None`

## Functions

### `get_finalization_reconcile_stale_after() -> timedelta`

Return the bounded delay before a missed handoff becomes replayable.

### `get_stale_processing_orphan_after() -> timedelta`

Return the bounded delay before a bare-`processing` row is a crash orphan.

Bounds the authoritative, server-owned admission fence
(``processing_admitted_at``), never caller-controlled ``created_at``. Distinct
from the durable-job replay window (which a lease already bounds); this path
owns no lease, so the value is clamped to a conservative floor (300s, longer
than any plausible live synchronous ``process_conversation`` run) and a
one-day ceiling so an operator misconfiguration cannot defer recovery for an
unbounded period. Classified as a reliability recovery knob; deploy default
is unset so the floor applies.

### `get_byok_abandoned_after() -> timedelta`

Return the bounded age after which a stranded BYOK job is abandoned.

Bounds the server-owned last-activity instant on the job. Clamped to a
one-day floor, so a live session that legitimately reconnects always wins,
and a 90-day ceiling, so an operator misconfiguration cannot defer the
disposition of an unownable row for an unbounded period. Classified as a
reliability recovery knob; the deploy default is unset, so the built-in
14-day default applies.

### `get_finalization_budget_requeue_delay() -> timedelta`

Return the bounded park before a budget-requeued job becomes replayable.

Clamped to a five-minute floor (the reconcile-stale window; a shorter park
would be indistinguishable from an ordinary retry) and a four-hour ceiling,
so an operator misconfiguration cannot defer a dying job's terminal for an
unbounded period. Classified as a reliability recovery knob; the deploy
default is unset, so the 45-minute built-in applies.

### `recovery_admission_refusal(uid: str, conversation: Mapping[str, Any], recovery_cutoff: datetime | None) -> str | None`

Bounded refusal reason for one SERVER_RECOVERY admission, or ``None``.

Checked against the outbox transaction's authoritative snapshot before writes,
and by the sweep for bounded, content-free action logs.

The one-attempt policy is structural: a row carrying any
``finalization_job_id`` (including a dead-lettered one) is refused rather
than minting a second finalization revision, because the deterministic
``(uid, conversation_id, revision)`` identity cannot safely re-admit a
terminal generation. Those rows page for manual review instead.

### `recording_session_lease_expiry(transaction: Any, recording_sessions_collection: Any | None, uid: str, conversation_id: str, conversation: Mapping[str, Any], now: datetime) -> datetime | None`

Read the live-session fence in the same transaction as recovery admission.

### `has_finalization_job_for_revision(transaction: Any, jobs_collection: Any, uid: str, conversation_id: str, revision: int) -> bool`

Read the deterministic generation even when its row bind is absent.

### `backfill_owner_available(transaction: Any, user_ref: Any, jobs_collection: Any) -> bool`

One outstanding historical generation per owner, across operator restarts.

### `create_or_get_finalization_intent(uid: str, conversation_id: str, *, requires_byok: bool, finalization_admission: Callable[[Mapping[str, Any]], FinalizationAdmission], trigger: ProcessingTrigger = ProcessingTrigger.CAPTURE_END, extra_updates: Mapping[str, Any] | None = None, recovery_cutoff: datetime | None = None, require_expired_recording_lease: bool = False, firestore_client: Any = None, expected_update_time: datetime | None = None, backfill_run_id: str | None = None, expected_session_revision: str | None = None) -> FinalizationIntent`

### `resume_blocked_byok_job_for_live_session(job_id: str, *, firestore_client: Any = None) -> FinalizationIntent`

### `claim_finalization_job(job_id: str, dispatch_generation: int, *, allow_byok: bool = False, lease_seconds: int = DEFAULT_LEASE_SECONDS, expected_uid: str | None = None, expected_conversation_id: str | None = None, count_worker_claim: bool = False, firestore_client: Any = None) -> FinalizationClaim`

### `mark_finalization_completed(job_id: str, dispatch_generation: int, lease_epoch: int, *, firestore_client: Any = None) -> bool`

### `complete_server_batch_capture(uid: str, conversation_id: str, capture: Mapping[str, Any], job_id: str, dispatch_generation: int, lease_epoch: int, *, firestore_client: Any = None) -> str`

### `defer_sync_revision_fence(job_id: str, dispatch_generation: int, lease_epoch: int, expected_revision: int | None, *, firestore_client: Any = None) -> bool`

### `mark_finalization_fenced(job_id: str, dispatch_generation: int, lease_epoch: int, *, firestore_client: Any = None) -> bool`

### `claim_finalization_fanout(job_id: str, dispatch_generation: int, lease_epoch: int, *, expected_discarded: bool = False, firestore_client: Any = None) -> FinalizationFanoutClaim`

### `mark_finalization_fanout_completed(job_id: str, dispatch_generation: int, lease_epoch: int, *, firestore_client: Any = None) -> bool`

### `mark_discarded_server_batch_fanout_completed(uid: str, conversation_id: str, job_id: str, dispatch_generation: int, lease_epoch: int, *, firestore_client: Any = None) -> bool`

### `mark_finalization_retryable(job_id: str, dispatch_generation: int, lease_epoch: int, failure_code: str = 'processing_failed', *, firestore_client: Any = None, count_attempt: bool = True, ownership_target_id: str | None = None) -> bool`

### `grant_finalization_budget_requeue(job_id: str, dispatch_generation: int, lease_epoch: int, cause: str, *, firestore_client: Any = None) -> str`

### `mark_finalization_dead_letter(job_id: str, dispatch_generation: int, lease_epoch: int, retry_count: int, *, failure_code: str = 'final_attempt_failed', firestore_client: Any = None) -> bool`

`@refresh_terminal_visibility_after_commit`

### `terminalize_exhausted_requeued_job(job_id: str, *, expected_status: str, expected_dispatch_generation: int, expected_lease_epoch: int, failure_code: str = 'final_attempt_failed', firestore_client: Any = None) -> bool`

### `get_finalization_job(job_id: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

### `record_meeting_receipt(uid: str, conversation_id: str, *, finalization_job_id: str | None, eligible: bool, reason: str, duration_s: float, dedup_speech_s: float, firestore_client: Any = None) -> dict[str, Any]`

### `mark_meeting_receipt_intent_persisted(job_id: str, intent_id: str, *, firestore_client: Any = None) -> bool`

### `mark_meeting_receipt_materialized(uid: str, conversation_id: str, intent_id: str, *, materialized_at: datetime, firestore_client: Any = None) -> bool`

### `get_meeting_receipt_reconcile_candidates(*, limit: int = 100, now: datetime | None = None, firestore_client: Any = None) -> list[dict[str, Any]]`

Return eligible receipts old enough to repair and still missing an intent id.

### `get_meeting_receipt_backfill_candidates(*, limit: int = 100, max_scan: int = 2000, resume_after_path: str | None = None, firestore_client: Any = None) -> dict[str, Any]`

Scan completed conversations fairly for legacy desktop meetings without receipts.

### `claim_finalization_replay(job_id: str, *, stale_after: timedelta, firestore_client: Any = None, byok_only: bool = False, max_attempts: int | None = None) -> FinalizationIntent`

### `recover_stranded_byok_jobs(*, limit: int = 50, firestore_client: Any = None) -> dict[str, int]`

Rotate through at most 50 rows per active status in creation-time order.

The candidate-query lever adds ``requires_byok == True`` before the page
cap; otherwise retain the existing all-payer age query. Persisted CAS cursors prevent a stable non-BYOK prefix from starving legacy
rows. Candidate reads are advisory; each reclaim rereads ownership inside a
transaction. Failed rows are revisited on the next rotation.

### `get_finalization_replay_candidates(*, limit: int = 100, firestore_client: Any = None) -> list[dict[str, Any]]`

Rotate a bounded due page even when every selected worker fails to advance.

Persist the original ordered values, not a document snapshot re-read after
mutation. A repaired/deleted last row must not rewind or skip the next page.
Freeze each sweep cutoff so recurring successors cannot keep the window
full forever. CAS fences competing scans. A crash after reservation delays
these rows until bounded wrap; it never removes the durable obligation.

### `get_finalization_replay_oldest_overdue_age_seconds(*, firestore_client: Any = None) -> float`

Measure the true head independently of the rotating replay window.

### `defer_finalization_replay(candidate: dict[str, Any], *, firestore_client: Any = None) -> bool`

Back off only the exact overdue snapshot that failed to make progress.

### `get_stale_processing_orphan_candidates(*, stale_after: timedelta, limit: int = 100, max_scan: int = 2000, resume_after_path: str | None = None, firestore_client: Any = None) -> dict[str, Any]`

Return a bounded window of processing orphans, including terminal-job rows.

Eligibility is bounded by the authoritative, server-owned admission fence
``processing_admitted_at`` — never caller-controlled ``created_at``. A bare
``processing`` row with no job or a terminal job, which is not ``deferred``, is:

* returned with ``legacy=False`` when its admission age exceeds
  ``stale_after`` (a genuine crash orphan ready for exactly one terminal), and
* returned with ``legacy=True`` when it predates the admission stamp (a
  stranded legacy row the caller must migrate by stamping the fence, never
  terminalized on first sight).

Fresh admissions under ``stale_after`` are filtered out and never returned.

The cross-user sweep is a single-equality ``collection_group`` query on
``status == 'processing'``. A single-field equality query is served by
Firestore's automatic single-field index, so no composite index is registered
or deployed and the query is deliberately not collection-scoped. Because
client-side exclusion (deferred / durable-job-owned / fresh / legacy) happens
after the page cap, the sweep pages with a ``start_after`` cursor so a stable
first page of excluded rows cannot starve a later eligible orphan.

Eventual discovery is guaranteed by a **persisted, rotated sweep cursor**.
Each invocation resumes from ``resume_after_path`` (the last-examined row) and
examines at most ``max_scan`` rows; when the collection is exhausted the
cursor wraps (``exhausted=True``), so a stable excluded prefix larger than any
per-invocation bound cannot permanently hide a later orphan — repeated bounded
sweeps cover the whole collection. The caller persists ``resume_after_path``
(or ``None`` once ``exhausted``) between invocations.

Returns ``{'candidates', 'resume_after_path', 'exhausted'}``.

### `scan_in_progress_conversations(*, page_size: int = 100, max_scan: int = 2000, resume_after_path: str | None = None, finished_before: datetime | None = None, firestore_client: Any = None, content_due_before: datetime | None = None) -> dict[str, Any]`

Return a bounded window of ``status == 'in_progress'`` conversation rows.

The default-off path preserves the status-only scan and main's explicit
content-bearing due scan. With the candidate-query lever and a caller cutoff,
the status-only scan instead pushes ``finished_at <= finished_before`` into
the query. The content-bearing fast recovery scan retains its own cutoff,
predicates and cursor behavior regardless of the candidate-query lever.
Lease and admission guards remain transactional.

The pushdown is admission-equivalent only while no uid can serve lifecycle
v2: ``recovery_admission_refusal`` clocks v2-serving uids by
``last_speech_at or finished_at`` (``speech_clock``), and v2 serving
suppresses legacy ``finished_at`` writes, so a v2-serving uid can hold a
missing or fresh ``finished_at`` with a stale ``last_speech_at``. Such a row
must stay reachable by this status-only catch-all (it is the only
``finished_at``-agnostic recovery owner), so while any v2 serve cohort can
exist (``LIFECYCLE_V2_MODE=serve`` or a configured shadow cohort) the
candidate shape is withheld and the status-only scan runs.

Returns ``{'rows', 'scanned', 'resume_after_path', 'exhausted'}`` where each
row is ``{'uid', 'conversation_id', 'path', 'data'}``.

### `get_in_progress_content_sweep_cursor(*, quiet: bool = False, firestore_client: Any = None) -> dict[str, Any]`

Read the CAS cursor and bounded job identities with optional ``admitted_at`` deadlines.

### `advance_in_progress_content_sweep_cursor(expected_generation: int, new_resume_after_path: str | None, *, pending_verifications: list[dict[str, Any]] | None = None, quiet: bool = False, firestore_client: Any = None) -> bool`

Atomically advance the self-heal sweep cursor; ``False`` on a CAS loss.

### `get_stale_processing_sweep_cursor(*, firestore_client: Any = None) -> dict[str, Any]`

Return the persisted sweep cursor and its CAS generation.

Returns ``{'resume_after_path': str | None, 'generation': int}``. The
generation is the compare-and-swap token a caller must hold to advance the
cursor; ``0`` when the document has never been written. Multiple backend-listen
pods share this single cursor, so the generation prevents a delayed scan from
rewinding another pod's advance.

### `advance_stale_processing_sweep_cursor(expected_generation: int, new_resume_after_path: str | None, *, firestore_client: Any = None) -> bool`

Atomically advance the sweep cursor; ``None`` rotates the next sweep to the top.

Returns ``False`` when another pod already advanced the cursor (the CAS
generation changed). The caller's sweep work is still valid — the exact-
generation fence in ``complete_orphan_conversation`` prevents double-terminalization
— but the cursor does not advance from this pod's perspective, so the next sweep
safely re-scans the same window.

### `get_meeting_receipt_backfill_cursor(*, firestore_client: Any = None) -> dict[str, Any]`

### `advance_meeting_receipt_backfill_cursor(expected_generation: int, new_resume_after_path: str | None, *, firestore_client: Any = None) -> bool`

### `renew_processing_lease(uid: str, conversation_id: str, *, firestore_client: Any = None) -> bool`

Renew the server-owned admission lease so recovery cannot mistake a live processor for a crash.

### `reacquire_deferred_processing(uid: str, conversation_id: str, *, firestore_client: Any = None) -> bool`

Atomically claim deferred ownership and renew the lease in one transaction.

### `recover_deferred_processing_failure(uid: str, conversation_id: str, *, firestore_client: Any = None) -> bool`

Atomically re-arm deferred enrichment without exposing a stuck processing row.

### `get_abandoned_byok_job_candidates(*, abandoned_after: timedelta, limit: int = 100, max_scan: int = 2000, resume_after_path: str | None = None, firestore_client: Any = None) -> dict[str, Any]`

Return a bounded window of BYOK jobs that no consumer can ever claim again.

The sweep never executes finalization or reads credentials. Its bounded
default single-field query selects all BYOK rows, including blocked_byok; eligibility
is checked after pagination and again in the terminal transaction:

* ``status`` in ``queued`` / ``leased`` / ``blocked_byok``.
* no live lease, if ``leased``.
* last live activity older than ``abandoned_after``. Prompt reclaim preserves
  that instant in ``byok_last_activity_at`` before updating bookkeeping;
  reconnect clears it and refreshes activity. Unknown age fails closed.

With the lever off, the sweep is a single-equality query on
``requires_byok == True``, served by Firestore's automatic single-field index
(no composite index is registered or deployed). Because exclusion happens
after the page cap, the sweep pages with a ``start_after`` cursor and stops
after ``max_scan`` rows; the caller persists ``resume_after_path`` (or
``None`` once ``exhausted``) so repeated bounded sweeps cover the whole
collection and a stable terminal prefix cannot starve a later stranded row.

With ``finjob_candidate_queries`` enabled the same name-ordered sweep
additionally filters to active statuses, excluding terminal history before
the page cap. Age stays client-side: BYOK activity takes precedence over
bookkeeping ``updated_at`` and legacy rows fall back to ``created_at``.

Returns ``{'candidates', 'resume_after_path', 'exhausted'}``.

### `abandon_byok_finalization_job(job_id: str, *, expected_status: str, expected_dispatch_generation: int, expected_lease_epoch: int, abandoned_after: timedelta, firestore_client: Any = None) -> ByokAbandonment`

`@refresh_terminal_visibility_after_commit`

Close one unownable BYOK job through its generation/ownership fence.

### `get_byok_abandonment_sweep_cursor(*, firestore_client: Any = None) -> dict[str, Any]`

Return the persisted BYOK sweep cursor and its CAS generation.

### `advance_byok_abandonment_sweep_cursor(expected_generation: int, new_resume_after_path: str | None, *, firestore_client: Any = None) -> bool`

Atomically advance the BYOK sweep cursor; ``None`` rotates the next sweep to the top.

### `get_finalization_job_summary(*, firestore_client: Any = None) -> dict[str, float | int]`

Publish generation-scoped outcomes and all-generation terminal inventory.

Only this startup/periodic summary performs the two server-side COUNTs;
no job documents are downloaded for stock or the rolling abandonment count.
Other totals retain fixed shard reads; ages read one indexed row per status.

## Internal functions

### `_candidate_queries_enabled() -> bool`

### `_now() -> datetime`

### `_claim_result(status: str, lease_epoch: int | None = None, attempt_count: int = 0, created_at: datetime | None = None) -> FinalizationClaim`

### `_is_current_lease(job: dict[str, Any], dispatch_generation: int, lease_epoch: int) -> bool`

### `_client(firestore_client: Any = None) -> Any`

### `_conversation_ref(client: Any, uid: str, conversation_id: str) -> Any`

### `_job_ref(client: Any, job_id: str) -> Any`

### `_projection_shard(job_id: str) -> int`

Choose a stable aggregate shard without exposing job identity in metrics.

### `_projection_shard_id(generation: str, shard: int) -> str`

### `_projection_ref_for_job(projection_collection: Any, job: Mapping[str, Any]) -> Any | None`

### `_record_projection_delta(transaction: Any, projection_collection: Any | None, job: Mapping[str, Any], **deltas: int) -> None`

Atomically add state deltas for an admitted projection generation.

A terminal replay returns before this helper, and Firestore retries rerun
the transaction against a fresh snapshot. Therefore each committed state
transition contributes exactly once without a per-job metrics side record.

### `_job_id(uid: str, conversation_id: str, revision: int) -> str`

### `_intent_from_job(job_id: str, data: dict[str, Any], *, created: bool = False) -> FinalizationIntent`

### `_no_finalization_intent(status: str) -> FinalizationIntent`

### `_conversation_has_finalization_content(uid: str, conversation: Mapping[str, Any], conversation_ref: Any, transaction: Any) -> bool`

Read current and pre-marker photo content within the admission transaction.

### `_snapshot_bound_projection_updates(uid: str, conversation: Mapping[str, Any], extra_updates: Mapping[str, Any] | None, *, transcript_corrections: list[dict] | None = None) -> dict[str, Any]`

Bind ``extra_updates`` to this snapshot, then keep projection fields only.

A later projection that binds here overwrites the display field (1.7c);
one that does not is dropped. Binding is the same helper every exit uses
— not a second write path per branch.

### `_non_projection_extra_updates(extra_updates: Mapping[str, Any] | None) -> dict[str, Any]`

Allowlisted caller metadata the create path may persist (calendar context).

### `_apply_snapshot_bound_projection(transaction: Any, conversation_ref: Any, uid: str, conversation: Mapping[str, Any] | None, extra_updates: Mapping[str, Any] | None, lifecycle_updates: Mapping[str, Any]) -> None`

Write snapshot-bound projection fields, then any exit-owned lifecycle.

The durable intent transaction's only conversation write. Projection
fields come from this helper alone: lifecycle keys in ``lifecycle_updates``
(job identity, generation, status, deferred, calendar context) are merged
after, and a projection key in that mapping cannot bypass the bind.

### `_create_or_get_finalization_intent_txn(transaction: Any, conversation_ref: Any, jobs_collection: Any, uid: str, conversation_id: str, requires_byok: bool, finalization_admission: Callable[[Mapping[str, Any]], FinalizationAdmission], now: datetime, *, projection_collection: Any | None = None, trigger: ProcessingTrigger = ProcessingTrigger.CAPTURE_END, extra_updates: Mapping[str, Any] | None = None, recovery_cutoff: datetime | None = None, recording_sessions_collection: Any | None = None, expected_update_time: datetime | None = None, backfill_run_id: str | None = None, expected_session_revision: str | None = None, account_deletion_ref: Any | None = None, require_expired_recording_lease: bool = False) -> FinalizationIntent`

Persist finalization ownership before any pusher or task handoff.

Non-fenced returns run ``_apply_snapshot_bound_projection`` in ``finally``.
A new exit inside the ``try`` is therefore bound automatically; do not
add a conversation write, or a return, outside that ``try``.

### `_resume_blocked_byok_job_txn(transaction: Any, job_ref: Any, now: datetime, projection_collection: Any | None = None) -> FinalizationIntent`

### `_claim_finalization_job_txn(transaction: Any, job_ref: Any, dispatch_generation: int, allow_byok: bool, lease_seconds: int, now: datetime, expected_uid: str | None = None, expected_conversation_id: str | None = None, projection_collection: Any | None = None, count_worker_claim: bool = False, account_deletion_collection: Any | None = None) -> FinalizationClaim`

### `_mark_finalization_completed_txn(transaction: Any, job_ref: Any, dispatch_generation: int, lease_epoch: int, now: datetime, projection_collection: Any | None = None) -> bool`

### `_complete_server_batch_capture_txn(transaction: Any, job_ref: Any, conversation_ref: Any, uid: str, conversation_id: str, capture: Mapping[str, Any], dispatch_generation: int, lease_epoch: int, now: datetime, projection_collection: Any | None = None) -> str`

Commit the raw-capture handoff and its job terminal as one generation.

No external fanout is owed by a zero-preview capture: register_recording
already reserved its durable batch obligation. All reads precede writes.

### `_defer_sync_revision_fence_txn(transaction: Any, job_ref: Any, conversation_ref_for_job: Callable[[str, str], Any], dispatch_generation: int, lease_epoch: int, expected_revision: int | None, now: datetime, projection_collection: Any | None = None) -> bool`

Return a losing processor's still-owned job to the durable replay queue.

A content CAS loss is not a terminal lifecycle change. Only the current
pre-fanout lease may yield; deletion, discard and replacement bindings win.
Reconciliation mints the next dispatch generation. A repeated old delivery
cannot yield twice or consume the next worker's lease.

### `_mark_finalization_fenced_txn(transaction: Any, job_ref: Any, dispatch_generation: int, lease_epoch: int, now: datetime, projection_collection: Any | None = None) -> bool`

Terminally complete a current lease that was fenced before fanout.

A discard or newer lifecycle generation can win after the job lease was
acquired. That is a successful no-fanout terminal outcome, not a retryable
processing failure. It must remain distinct from normal completion so a
replay cannot mistake it for a delivered external integration.

### `_fanout_key(job: dict[str, Any]) -> str`

### `_fenced_finalization_update(now: datetime) -> dict[str, Any]`

Return the terminal no-fanout state shared by every fencing boundary.

### `_fanout_claim(status: str, fanout_key: str | None) -> FinalizationFanoutClaim`

### `_conversation_admits_fanout(conversation: Mapping[str, Any], job: Mapping[str, Any], job_id: str) -> bool`

Require the immutable job binding to still name a completed conversation.

### `_claim_finalization_fanout_txn(transaction: Any, job_ref: Any, dispatch_generation: int, lease_epoch: int, now: datetime, conversation_ref_for_job: Callable[[str, str], Any], projection_collection: Any | None = None, expected_discarded: bool = False) -> FinalizationFanoutClaim`

Claim fanout only if this job still owns the completed conversation.

Reading the conversation in this Firestore transaction makes a concurrent
discard or newer finalization revision retry the transaction before the
fanout lease can commit.  The losing state is terminally fenced here,
rather than leaving a retryable leased job for either worker to replay.

### `_mark_finalization_fanout_completed_txn(transaction: Any, job_ref: Any, dispatch_generation: int, lease_epoch: int, now: datetime) -> bool`

### `_complete_discarded_server_batch_fanout_txn(transaction: Any, job_ref: Any, conversation_ref: Any, dispatch_generation: int, lease_epoch: int, now: datetime) -> bool`

Close a discarded zero-preview fanout and advance its still-bound parent.

The parent is still `processing` from the raw capture. Without this write a
restore's batch admission fails require_record_audio_barrier until stale
orphan reconciliation. Both writes commit together. All reads precede writes.

### `_mark_finalization_retryable_txn(transaction: Any, job_ref: Any, dispatch_generation: int, lease_epoch: int, failure_code: str, now: datetime, projection_collection: Any | None = None, count_attempt: bool = True, ownership_target_id: str | None = None) -> bool`

### `_grant_finalization_budget_requeue_txn(transaction: Any, job_ref: Any, dispatch_generation: int, lease_epoch: int, cause: str, now: datetime, projection_collection: Any | None = None) -> str`

Grant the single delayed requeue of an attempt-budget-exhausted lease.

Returns ``'requeued'``, or a refusal code: ``'missing'``, ``'conflict'``
(fence loss, committed fanout, or a BYOK row — the pusher path dead-letters
those immediately), ``'not_requeueable'`` (never-requeue cause), or
``'already_requeued'``. No enqueue happens here: the row is parked at
``now + get_finalization_budget_requeue_delay()`` so the existing replay
sweep mints the next generation only once the delay has elapsed.

### `_mark_finalization_dead_letter_txn(transaction: Any, job_ref: Any, dispatch_generation: int, lease_epoch: int, retry_count: int, now: datetime, conversation_ref_for_job: Callable[[str, str], Any] | None = None, projection_collection: Any | None = None, failure_code: str = 'final_attempt_failed', time_zone_for_uid: Callable[[str], str | None] | None = None, calendar_probe: Callable[[Mapping[str, Any]], bool | None] | None = None) -> bool`

### `_dead_letter_finalization_job(transaction: Any, job_ref: Any, job: Mapping[str, Any], retry_count: int, now: datetime, conversation_ref_for_job: Callable[[str, str], Any] | None, projection_collection: Any | None, failure_code: str, time_zone_for_uid: Callable[[str], str | None] | None, calendar_probe: Callable[[Mapping[str, Any]], bool | None] | None = None) -> bool`

Shared terminal write; caller must transactionally fence lease or stale replay.

### `_terminalize_exhausted_requeued_job_txn(transaction: Any, job_ref: Any, expected_status: str, expected_dispatch_generation: int, expected_lease_epoch: int, failure_code: str, now: datetime, conversation_ref_for_job: Callable[[str, str], Any] | None = None, projection_collection: Any | None = None, time_zone_for_uid: Callable[[str], str | None] | None = None) -> bool`

Terminalize exactly the scanned requeue-exhausted queued row.

The delivery-independent close of the silent tail: a queued job whose
second attempt budget burned with no final worker delivery. Fenced on the
scanned snapshot (status / dispatch generation / lease epoch, the pattern
of ``_abandon_byok_finalization_job_txn``): only a ``queued`` row is
terminalized — a leased row still belongs to a live or expirable worker
and is left to the claim paths. The terminal write and the bound
conversation close reuse the exact field set and helpers of
``_mark_finalization_dead_letter_txn``.

### `_record_meeting_receipt_txn(transaction: Any, conversation_ref: Any, jobs_collection: Any, uid: str, conversation_id: str, finalization_job_id: str | None, eligible: bool, reason: str, duration_s: float, dedup_speech_s: float, now: datetime) -> dict[str, Any]`

Create the finalization-job receipt once and project its verdict to the conversation.

### `_claim_finalization_replay_txn(transaction: Any, job_ref: Any, stale_after: timedelta, now: datetime, projection_collection: Any | None = None, byok_only: bool = False, conversation_ref_for_job: Callable[[str, str], Any] | None = None, max_attempts: int | None = None, time_zone_for_uid: Callable[[str], str | None] | None = None, terminal_owner_allowed: Callable[[Any, Mapping[str, Any]], bool] | None = None) -> FinalizationIntent`

### `_replay_terminal_owner_allowed(transaction: Any, job: Mapping[str, Any], client: Any) -> bool`

Retain worker admission fences before replay writes account-owned data.

### `_advance_finalization_replay_cursor_txn(transaction: Any, ref: Any, generation: int, cursor: dict[str, Any] | None) -> bool`

### `_advance_in_progress_content_sweep_cursor_txn(transaction: Any, doc_ref: Any, expected_generation: int, new_resume_after_path: str | None, pending_verifications: list[dict[str, Any]], now: datetime) -> bool`

CAS-update the self-heal sweep cursor and pending-verification list atomically.

Same generation fence as ``_advance_stale_processing_sweep_cursor_txn``; a
losing writer returns ``False`` and its pending list is not persisted, so
the next tick re-admits nothing the winner already claimed (the admission
transaction itself is the real fence — this list is verification state).

### `_advance_stale_processing_sweep_cursor_txn(transaction: Any, doc_ref: Any, expected_generation: int, new_resume_after_path: str | None, now: datetime) -> bool`

CAS-update the sweep cursor inside a Firestore transaction.

Returns ``True`` only when the persisted generation still equals
``expected_generation`` — proving no other pod advanced the cursor between
this pod's read and write. On success the cursor advances and the generation
bumps, so a delayed competing writer holding the old generation is fenced out
(``False``) and cannot rewind progress.

### `_renew_processing_lease_txn(transaction: Any, conversation_ref: Any, now: datetime) -> bool`

Refresh the admission lease on a still-processing row owned by a live processor.

### `_reacquire_deferred_processing_txn(transaction: Any, conversation_ref: Any, now: datetime) -> bool`

Atomically claim a deferred row and renew its admission lease.

``deferred=True`` is the compare-and-swap ownership token: concurrent
first opens may both observe it before this transaction, but only one can
clear it and launch enrichment. A completed deferred row represents an
earlier enrichment failure and is reopened for an explicit retry.

### `_job_last_activity_at(job: Mapping[str, Any]) -> datetime | None`

Return the most recent server-owned activity instant on a job.

### `_byok_abandonment(status: str, conversation_outcome: str = 'none') -> ByokAbandonment`

### `_abandon_byok_finalization_job_txn(transaction: Any, job_ref: Any, expected_status: str, expected_dispatch_generation: int, expected_lease_epoch: int, cutoff: datetime, now: datetime, conversation_ref_for_job: Callable[[str, str], Any] | None = None, projection_collection: Any | None = None, time_zone_for_uid: Callable[[str], str | None] | None = None) -> ByokAbandonment`

Terminalize exactly the scanned unownable BYOK generation, fencing every live owner.

Verified inside the transaction, immediately before the write: the job still
requires BYOK, is still queued, leased, or blocked_byok, still carries
the scanned status / dispatch generation / lease epoch (so a live session
that resumed or claimed it in the meantime wins), holds no unexpired lease,
and is still older than the abandonment cutoff. Any divergence is an expected
CAS fencing, never a terminalization of live work.

The terminal is honest: ``dead_letter`` with ``last_failure_code``
``byok_session_abandoned``, distinct from ``final_attempt_failed``. No
finalization is attempted and no fanout is delivered.

The bound conversation is read before the first write, so its terminal (when
it is still ``processing``) commits atomically with the job's. It is moved to
``completed`` rather than ``failed``/``discarded``: exactly the choice
``complete_orphan_conversation`` makes, so the user's recording stays
retrievable and reprocessable with their own keys instead of being hidden.
