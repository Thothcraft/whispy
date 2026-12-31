# `utils.cloud_tasks`

<small>`utils/cloud_tasks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/cloud_tasks.py)</small>

Cloud Tasks dispatch + OIDC verification for the v2 sync pipeline.

The /v2/sync-local-files fast path enqueues one named task per sync job;
Cloud Tasks POSTs it back to /v2/sync-jobs/run on the backend-sync service
with an OIDC token minted for SYNC_TASKS_INVOKER_SA.

All functions fail closed when the SYNC_TASKS_* env vars are unset: enqueue
raises and verification returns 403 — the handler ships in the shared image
to services that must never accept task traffic. A caller that has already
staged audio must not start an inline worker after an enqueue exception: a
lost create-task acknowledgement can mean the deterministic named task exists.
Quarantine recovery is separately fenced by RecoveryStore.start: its task and
inline fallback adopt the same paid token and cannot both invoke the provider.

**`DISPATCH_DEADLINE_SECONDS`** = `1500`

**`SYNC_JOB_TASK_PAYLOAD_KEYS`** = `frozenset({'schema_version', 'job_id', 'uid', 'raw_blob_paths', 'source', 'should_lock', 'conversation_id', 'recording_s`

**`SYNC_JOB_SEQUENCED_TASK_PAYLOAD_KEYS`** = `SYNC_JOB_TASK_PAYLOAD_KEYS | {'sequencer_epoch'}`

**`SYNC_JOB_OPTIONAL_TASK_PAYLOAD_KEYS`** = `frozenset({'capture_evidence_claims', 'capture_received_at', 'budget_deferrals', 'redrive_mode', 'raw_capture_paths', 'w`

**`PRODUCTION_DATA_PROJECTS`** = `frozenset({'based-hardware'})`

**`CONVERSATION_BATCH_PURGE_PATH`** = `'/v1/conversations/deletion-batch-purges/run'`


## class `AccountDeletionTaskAuthentication(NamedTuple)`

Verified Cloud Tasks identity plus its narrowly scoped audience lane.

- **`retry_count`** = `int`

## Functions

### `sync_job_payload_keys_valid(keys: Iterable[str], *, allow_sequenced: bool = True) -> bool`

True when keys are a durable sync job schema plus only optional keys.

### `get_sync_tasks_max_attempts() -> int`

### `is_cloud_tasks_dispatch_enabled() -> bool`

### `is_sync_backfill_routing_enabled() -> bool`

### `is_audio_merge_dispatch_enabled() -> bool`

### `is_account_deletion_dispatch_enabled() -> bool`

### `assert_inline_account_deletion_permitted() -> None`

Refuse to execute a wipe in-process against production data.

``OMI_ENV_STAGE`` is unset on a developer machine, so the production guard
below returns early there while ``.env`` still points at the production
project. That combination made a local backend run a wipe executor for real
accounts. The project a process is pointed at is the honest test, and it is
one no local run can forget to set.

### `validate_account_deletion_dispatch_configuration() -> None`

Reject a production process that could execute deletion wipes inline.

Account deletion is intentionally different from sync's staged rollout: an
accepted deletion request must have one durable, OIDC-protected execution
owner. Keeping this check at process startup prevents a missing deploy
binding from silently falling back to the in-process dispatcher.

### `assert_account_deletion_queue_exists(client: Any = None) -> None`

Prove the configured queue resolves, not merely that its name is set.

Reading env vars said "configured" for a month while the queue did not
exist, so every dispatch 404'd behind an accepted deletion request. Only a
definitive NotFound fails startup; an unreachable Cloud Tasks API is an
unanswered question, not a proven absence.

### `conversation_erasure_queues() -> tuple[str, ...]`

Queues that may hold a batch-purge or erasure task, dispatch target first.

These units run on their own queue (``CONVERSATION_ERASURE_TASKS_QUEUE``) so a
cleanup burst cannot queue in front of account wipes. Unset, they stay on
``ACCOUNT_DELETION_TASKS_QUEUE``, where revisions predating the split also
sent them; those tasks run there, so that queue is always the second place to look.

### `is_conversation_batch_purge_dispatch_configured() -> bool`

Conversation batch purges use the account-deletion handler host and invoker identity.

### `conversation_batch_purge_task_id(job_id: str, generation: int) -> str`

### `conversation_erasure_task_id(job_id: str, generation: int) -> str`

### `enqueue_conversation_batch_purge(job_id: str, generation: int, *, erasure: bool = False, queue: Optional[str] = None) -> None`

Dispatch one generation of a durable purge (or accepted-delete erasure) obligation to backend-sync.

The payload stays opaque. An erasure carries ``kind``; a consumer that predates
it looks the id up among purge obligations, answers ``missing``, and the
erasure is redriven. ``queue`` defaults to the first of ``conversation_erasure_queues``.

### `conversation_batch_purge_task_pending(job_id: str, generation: int, *, erasure: bool = False) -> bool`

Whether this generation's task is still in a queue (waiting, delivering, or between retries).

Only an authoritative NotFound in every queue that may hold it proves it gone;
any other probe failure raises.

### `conversation_batch_purge_consumer_ready() -> Optional[bool]`

Probe the live handler URL without credentials: does the serving consumer have the route?

The new handler rejects the unauthenticated probe with its own 403
("Missing bearer token"); a revision without the route answers 404/405.
None means the probe itself failed (network), which proves nothing.

### `is_listen_finalization_dispatch_enabled() -> bool`

Whether platform-key listen finalization uses its durable worker.

### `is_listen_finalization_dispatch_configured() -> bool`

Retain the existing live-admission mode and nonempty-binding contract.

### `is_listen_finalization_tasks_configured() -> bool`

Validate the replay worker binding without changing live admission.

This is syntax validation, not a queue-existence or IAM probe. Validate the
raw values used by enqueue, rather than accepting whitespace after strip().

### `get_account_deletion_tasks_max_attempts() -> int`

### `get_listen_finalization_tasks_max_attempts() -> int`

Must mirror the dedicated finalization queue's maxAttempts setting.

### `enqueue_named_task(queue: str, url: str, task_id: str, payload: Dict[str, Any], *, audience: Optional[str] = None, invoker_sa: Optional[str] = None, schedule_at: Optional[int] = None) -> None`

Enqueue one named HTTP task. Duplicate names are treated as success —
Cloud Tasks deduplicates named tasks. Any other failure raises.

### `named_task_exists(queue: str, task_id: str) -> bool`

Probe scheduling custody only; never request a task's FULL payload view.

Only an authoritative NotFound permits replacing an exhausted wake. A
permission/transport error must preserve the old name and durable debt.

### `enqueue_sync_job(payload: Dict[str, Any], *, dispatch_attempt: int = 0, schedule_at: Optional[int] = None) -> None`

Enqueue one named HTTP task for a sync job.

Sequenced redrives use a persisted dispatch attempt in the task name while
retaining the execution epoch in the payload. Re-enqueueing that attempt is
idempotent; a later attempt can bypass a deleted task's name tombstone.

Duplicate names are success. Callers retry the same name a bounded number
of times, then retain staged retry material if acknowledgement remains
uncertain; they never fall back inline after submitting this task.

Queue selection stays on the main queue unless SYNC_BACKFILL_ROUTING_ENABLED
is true, the payload lane is backfill, and both SYNC_BACKFILL_TASKS_QUEUE
and SYNC_BACKFILL_TASKS_HANDLER_URL are set. Missing backfill env falls
back to the main queue so a job is never dropped.

The two-lane split was collapsed in #10400 after a customer incident: every
offline upload classifies as backfill (no server capture proof), and the
backfill worker then admitted only a few jobs at once, so Cloud Tasks
retried the surplus with exponential backoff until recordings sat
unprocessed for many hours. Restoring the split is gated default-off
because the backfill worker is now maxScale 30 / concurrency 1
(request-based) rather than the ~4-dispatch lane that caused the incident.
The lane label is always carried on the payload for metering and reporting.

### `enqueue_sync_job_budget_replacement(payload: Dict[str, Any], schedule_at: int) -> None`

Schedule the delayed replacement for a handler-budget expiry.

The completing task's own name stays tombstoned by Cloud Tasks for about
an hour, so the replacement embeds the schedule in its ``-rb`` name:
concurrent expiries deduplicate, and a later expiry of the same job gets a
fresh name instead of being swallowed. The caller schedules past the
preserved run lock's TTL so the replacement never defers against its own
predecessor.

### `enqueue_sync_uid_wake(uid: str, uid_hash: str, deadline: int) -> None`

Wake a cutover-delayed UID without occupying a worker during the wait.

### `enqueue_audio_merge_job(payload: Dict[str, Any]) -> None`

Enqueue one named merge task per (conversation, audio_file).

Task name am-{conversation_id}-{audio_file_id} dedupes concurrent enqueues
from /urls polling; the handler's artifact-exists check covers the rest.

The OIDC audience is the merge handler URL, not the sync-jobs audience.
backend-sync-backfill clones backend-sync's env and overlays
SYNC_TASKS_HANDLER_URL / SYNC_TASKS_OIDC_AUDIENCE onto the backfill
worker; AUDIO_MERGE_HANDLER_URL still names backend-sync. Minting the
sync-jobs audience for a merge task makes backend-sync reject it 403.

schema_version 2 = conversation-level artifact build: the name embeds the
audio_files fingerprint so a rebuild after late chunks gets a fresh name
and isn't swallowed by the named-task tombstone. 'amc-' cannot collide with
per-part names (audio_file ids are UUIDv4).

### `enqueue_audio_merge_job_deferred(payload: Dict[str, Any], delay_seconds: int) -> None`

Re-enqueue a merge task that ran into a destructive-operation fence.

The ``-dd{n}`` suffix (n = ``payload['destructive_deferrals']``) escapes the
original name's tombstone, and ``schedule_at`` places the new task after the
gate has cleared. Gate holds last seconds to a few minutes.

### `enqueue_account_deletion_wipe(wipe_job_id: str) -> None`

Wake one durable deletion job without exposing a user identifier.

The Firestore job is canonical. Cloud Tasks diagnostics must not contain a
Firebase uid; the OIDC handler resolves the uid only after looking up this
opaque job identifier.

### `listen_finalization_binding() -> dict[str, str]`

### `enqueue_listen_finalization_job(job_id: str, dispatch_generation: int, *, schedule_at: Optional[int] = None) -> None`

Wake the finalizer with opaque routing data only.

The Firestore job is canonical.  The task intentionally contains neither a
uid nor any conversation/BYOK material so Cloud Tasks diagnostics cannot
expose user content or credentials.

### `verify_configured_cloud_tasks_oidc(request: Request, *, audience: str | list[str], invoker_sa: str, log_failure: bool = True) -> int`

Verify a configured task audience and issuer; returns task retry count.

Sync function on purpose — verify_oauth2_token fetches Google certs over
HTTP, and FastAPI runs sync dependencies in the threadpool.

### `verify_cloud_tasks_oidc(request: Request) -> int`

FastAPI dependency for sync-job task routes.

### `verify_audio_merge_cloud_tasks_oidc(request: Request) -> int`

FastAPI dependency for audio-merge task routes.

Audience is the merge handler URL so an enqueuer whose SYNC_TASKS_*
audience names a different service (backend-sync-backfill) can still
mint a token the merge handler will accept.

### `verify_account_deletion_cloud_tasks_oidc(request: Request) -> AccountDeletionTaskAuthentication`

Verify deletion tasks.

### `verify_conversation_batch_purge_cloud_tasks_oidc(request: Request) -> int`

Audience is this handler's own URL, minted from the same env as the task URL.

### `verify_listen_finalization_cloud_tasks_oidc(request: Request) -> int`

FastAPI dependency for the isolated listen finalization task route.

## Internal functions

### `_get_tasks_client() -> tasks_v2.CloudTasksClient`

### `_get_auth_request() -> google_auth_requests.Request`

### `_handler_url() -> str`

### `_oidc_audience() -> str`

### `_audio_merge_handler_url() -> str`

### `_account_deletion_oidc_audience() -> str`

### `_invoker_sa() -> str`

### `_conversation_batch_purge_handler_url() -> str`

Same backend-sync host as the account-deletion handler, different path.

### `_conversation_batch_purge_task_name(job_id: str, generation: int, erasure: bool) -> str`

### `_listen_finalization_tasks_binding() -> tuple[str, str, str, str, str]`

### `_enqueue_sync_job_routed(payload: Dict[str, Any], task_id: str, schedule_at: Optional[int]) -> None`

Create one named sync-job task, preferring the gated backfill queue.

### `_audio_merge_task_id(payload: Dict[str, Any]) -> str`

### `_listen_finalization_handler_url() -> str`

### `_listen_finalization_audience() -> str`

### `_listen_finalization_invoker_sa() -> str`
