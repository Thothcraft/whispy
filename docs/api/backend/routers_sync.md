# `routers.sync`

<small>`routers/sync.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/sync.py)</small>

Offline capture sync surface: manifest admission, /v2/sync-local-files intake,
the OIDC sync/audio-merge job runners, and playback URL serving.

Fresh and backfill traffic are deliberately split -- backfill never falls back
into fresh/inline capacity and fresh keeps only a bounded inline fallback -- and
job polling is window-admitted because an unbounded reconciler drain produced the
2026-10 edge 429 storm (app/docs/sync-poll-storm.md documents the mechanism).

**`SYNC_DISPATCH_HOLD_RETRY_AFTER_SECONDS`** = `60`

**`SYNC_DISPATCH_HOLD_RECHECK_SECONDS`** = `2.0`

**`SYNC_DISPATCH_HOLD_RECHECK_INTERVAL_SECONDS`** = `0.1`

**`AUDIO_SAMPLE_RATE`** = `16000`

**`_V1_DEPRECATION_HEADERS`** = `{'Deprecation': 'true', 'Link': '</v2/sync-local-files>; rel="successor-version"'}`

**`SESSION_CLAIM_TRAILING_SLACK_SECONDS`** = `60.0`

**`SYNC_JOB_RESPONSE_MARGIN_SECONDS`** = `120.0`

**`SYNC_JOB_ROUTE_TIMEOUT_SECONDS`** = `float(os.environ.get('HTTP_SYNC_JOBS_RUN_TIMEOUT') or 1500)`

**`SYNC_TRANSACTION_RETRY_SAFETY_MARGIN_SECONDS`** = `120.0`

**`SYNC_JOB_HANDLER_BUDGET_SECONDS`** = `_resolve_sync_job_handler_budget(SYNC_JOB_ROUTE_TIMEOUT_SECONDS, os.environ.get('SYNC_JOB_HANDLER_BUDGET_SECONDS'))`

**`SYNC_JOB_BUDGET_REPLACEMENT_DELAY_SECONDS`** = `RUN_LOCK_TTL_SECONDS + 60`

**`SYNC_JOB_BUDGET_REPLACEMENT_ENQUEUE_TIMEOUT_SECONDS`** = `_resolve_sync_job_replacement_enqueue_timeout(SYNC_JOB_ROUTE_TIMEOUT_SECONDS, SYNC_JOB_HANDLER_BUDGET_SECONDS)`

**`SYNC_JOB_POST_ATTEMPT_CLEANUP_TIMEOUT_SECONDS`** = `SYNC_JOB_BUDGET_REPLACEMENT_ENQUEUE_TIMEOUT_SECONDS / 2`

**`SYNC_JOB_HANDLER_BUDGET_DEFERRED_STATUS`** = `'deferred_handler_budget'`

**`SYNC_JOB_BUDGET_DEFERRALS_PAYLOAD_KEY`** = `'budget_deferrals'`

**`AUDIO_MERGE_DESTRUCTIVE_DEFERRALS_MAX`** = `6`


## class `AudioDownloadPendingResponse(BaseModel)`

- **`status`** = `str`
- **`poll_after_ms`** = `int`

## Functions

### `async create_sync_capture_manifest(payload: SyncCaptureManifestRequest, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'), x_device_id_hash: Optional[str] = Header(None, alias='X-Device-Id-Hash'), x_app_version: Optional[str] = Header(None, alias='X-App-Version'))`

`@router.post('/v2/sync-capture-manifest', response_model=SyncCaptureManifestResponse)`

### `async record_sync_capture_end(payload: SyncCaptureEndRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v2/sync-capture-end', response_model=SyncCaptureEndResponse)`

The phone states that a recording ended and how much of it is uploaded.

Stored on the recording's own session document. It lets notes start once
the recording's speech has landed, without the arrival-quiet wait. It never
changes custody and never deletes or finalizes anything itself.

### `precache_conversation_audio_endpoint(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/sync/audio/{conversation_id}/precache', response_model=AudioPrecacheResponse, tags=['v1'])`

Warm the audio cache for a conversation.
Returns immediately - caching happens in background.

### `get_audio_signed_urls_endpoint(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/sync/audio/{conversation_id}/urls', response_model=AudioUrlsResponse, tags=['v1'])`

Get signed URLs for all audio files in a conversation.
Synchronously caches the first uncached file for immediate playback.
Remaining files are cached in background.

Returns:
    List of audio file info with signed_url (if cached) or status "pending"

### `download_audio_file_endpoint(conversation_id: str, audio_file_id: str, request: Request, format: str = Query(default='wav', regex='^(wav|pcm)$'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/sync/audio/{conversation_id}/{audio_file_id}', tags=['v1'], response_class=StreamingResponse, responses={200: {'description': 'Audio stream.', 'content': {'audio/wav': {'schema': {'type': 'string', 'format': 'binary'}}, 'audio/mpeg': {'schema': {'type': 'string', 'format': 'binary'}}, 'application/octet-stream': {'schema': {'type': 'string', 'format': 'binary'}}}}, 202: {'description': 'Audio artifact is being prepared.', 'model': AudioDownloadPendingResponse}, 206: {'description': 'Partial audio stream.', 'content': {'audio/wav': {'schema': {'type': 'string', 'format': 'binary'}}, 'audio/mpeg': {'schema': {'type': 'string', 'format': 'binary'}}, 'application/octet-stream': {'schema': {'type': 'string', 'format': 'binary'}}}}})`

Download audio file from private cloud sync in the specified format.
Merges chunks on-demand.

Args:
    conversation_id: ID of the conversation
    audio_file_id: ID of the audio file within the conversation
    request: FastAPI Request object (for Range header)
    format: Output format - 'wav' or 'pcm' (raw) (default: wav)
    uid: User ID (from authentication)

Returns:
    StreamingResponse with the audio file in the requested format.
    Returns 206 Partial Content for Range requests, 200 OK for full file.

### `sync_local_files(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/sync-local-files', deprecated=True, status_code=410)`

Retired by legacy-retire C6; v2 is the successor and the client retains local audio.

### `async sync_local_files_v2(files: List[UploadFile] = File(...), uid: str = Depends(auth.get_current_user_uid), conversation_id: str = Query(None, description='Target conversation ID to attach audio to (auto-sync from live capture)'), recording_session_id: Optional[str] = Query(None, description='Client recording session id. When conversation_id is omitted and one conversation for this user, source, and device already carries this id, attach the audio to that conversation.'), audio_start_seconds: Optional[float] = Query(None), audio_end_seconds: Optional[float] = Query(None), repair_job_id: Optional[str] = Query(None, description='Original batch job for an exact custody repair bundle'), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'), x_device_id_hash: Optional[str] = Header(None, alias='X-Device-Id-Hash'), x_app_version: Optional[str] = Header(None, alias='X-App-Version'), x_request_id: Optional[str] = Header(None, alias='X-Request-ID'), x_cloud_trace_context: Optional[str] = Header(None, alias='X-Cloud-Trace-Context'), x_omi_sync_capture_manifest: Optional[str] = Header(None, alias='X-Omi-Sync-Capture-Manifest'), x_omi_capture_evidence: Optional[str] = Header(None, alias='X-Omi-Capture-Evidence', include_in_schema=False), x_omi_firmware_version: Optional[str] = Header(None, alias='X-Omi-Firmware-Version'), x_omi_device_model: Optional[str] = Header(None, alias='X-Omi-Device-Model'), x_omi_conversation_geolocation: Optional[str] = Header(None, alias='X-Omi-Conversation-Geolocation'), x_omi_upload_trace: Optional[str] = Header(None, alias='X-Omi-Upload-Trace', include_in_schema=False))`

`@router.post('/v2/sync-local-files', status_code=202, response_model=SyncJobStartResponse, responses=SYNC_LOCAL_FILES_V2_RESPONSES)` `@max_part_size(SYNC_AUDIO_MAX_PART_SIZE)` `@custody_lease.custody_upload`

Async version of sync-local-files. Saves raw files and returns 202
immediately, then runs the full pipeline (decode → VAD → STT → LLM) as
an async background task. The app polls GET /v2/sync-local-files/{job_id}.

### `release_sync_upload_hold(job_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v2/sync-local-files/{job_id}/release-hold', response_model=SyncUploadHoldReleaseResponse)`

Precise owner-authenticated user-open hint; no priority promotion.

Generic polling, Home refresh and app foreground never call this operation.
The normal per-owner limiter bounds repeated hints; wrong-owner and unknown
handles have the same response. The producer kill switch does not gate it.

### `get_sync_job_status(job_id: str, uid: str = Depends(auth.get_current_user_uid), surface_open: bool = False, x_omi_custody_repair_protocol: Optional[str] = Header(None, alias='X-Omi-Custody-Repair-Protocol'))`

`@router.get('/v2/sync-local-files/{job_id}', response_model=SyncJobStatusResponse, response_model_exclude_none=True)`

Poll for the status of an async sync job.

### `async sweep_sync_backfill_sequencer(_retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/sync-backfill-sequencer/sweep', include_in_schema=False)` `@read_origin('job:sync_backfill_sequencer')`

### `async wake_sync_backfill_uid(request: Request, _retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/sync-backfill-sequencer/wake', include_in_schema=False)`

### `async run_sync_job(request: Request, task_retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/sync-jobs/run', include_in_schema=False)` `@sync_snapshot_resolve_job`

Persisted sequencer epochs survive the kill switch; old tasks keep their legacy path.

### `async run_audio_merge_job(request: Request, task_retry_count: int = Depends(verify_audio_merge_cloud_tasks_oidc))`

`@router.post('/v2/audio-merge-jobs/run', include_in_schema=False)`

### `async sweep_cap_hold_recovery(_retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/cap-hold-recovery/sweep', include_in_schema=False)` `@read_origin('job:cap_hold_recovery')`

### `async run_batch_census(_retry_count: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v2/batch-census/run', include_in_schema=False)` `@read_origin('job:batch_census')`

Exact per-stock counts and oldest ages for the batch census registry.

## Internal functions

### `async _stage_files_to_gcs_with_hold_recheck(paths: List[str]) -> None`

### `async _offer_shadow_upload(**kwargs) -> None`

### `async _renew_custody_lease(uid, conversation_id)`

### `_store_capture_end(uid: str, recording_session_id: str, marker: dict) -> str`

### `_get_sync_rate_limit_telemetry_fields(uid: str) -> Dict[str, object]`

Load rejection-only account metadata without affecting the response path on read failures.

### `async _fair_use_restriction_response(*, uid: str, retry_after: int | None, client_platform: object, device_hash: object, app_version: object, request_id: object = None, cloud_trace_context: object = None, base_headers: Optional[Dict[str, str]] = None, extra_content: Optional[Dict[str, object]] = None) -> JSONResponse`

### `_backfill_day_cap_defers(uid: str, lane: SyncLane, repair_identity: Optional[str], allowance: Any) -> bool`

Whether the unlimited_v2 backfill day cap defers this upload (historical lane only, never repairs).

### `async _maintain_uid_sequencer_lease(uid: str, job_id: str, epoch: int, stop: asyncio.Event, owner: asyncio.Task | None) -> None`

### `_resolve_sync_job_handler_budget(route_timeout_seconds: float, override: Optional[str], *, dispatch_deadline_seconds: float = DISPATCH_DEADLINE_SECONDS, run_lock_ttl_seconds: float = RUN_LOCK_TTL_SECONDS) -> float`

### `_resolve_sync_job_replacement_enqueue_timeout(route_timeout_seconds: float, budget_seconds: float, *, dispatch_deadline_seconds: float = DISPATCH_DEADLINE_SECONDS, run_lock_ttl_seconds: float = RUN_LOCK_TTL_SECONDS) -> float`

### `_is_handler_budget_deferral(response: JSONResponse) -> bool`

### `_budget_deferral_fallback(reason: str, outcome: str) -> JSONResponse`

The 409 keeps the queue — not this handler — owning the retry; record the
switch so the deferred-recovery path cannot fail dark.

### `_consume_detached_outcome(task: asyncio.Future) -> None`

Retrieve a detached task's eventual outcome once it settles, so a late
failure of work its handler has stopped waiting on cannot resurface as an
unretrieved-exception warning.

### `_is_uncertain_enqueue_error(error: BaseException) -> bool`

Whether a failed replacement enqueue leaves the task's existence unknown.

A Cloud Tasks transport/deadline failure cannot prove the named task was
not created: the create request may have been received and executed before
the error surfaced. Those outcomes must keep the deferred marker guarding
the poll window instead of clearing it as a proven non-creation.

### `async _clear_deferral_marker_after_failed_replacement(marker_write: Optional[asyncio.Future], job_id: str, post_budget_deadline: float) -> None`

Clear a deferral marker whose replacement chain failed, ordered safely.

The marker suppresses stale detection until the instant the replacement
would have run; with no replacement scheduled that window is an
unnecessary nonterminal stall outlasting the preserved lock, so clear it
before handing the retry back to the queue. Best-effort and bounded by
the remaining headroom on the one shared post-attempt cleanup deadline —
a lost clear only keeps today's stall.

The clear is ordered behind the marker write: an expiry cancels only the
await, so the write's CAS can still be mid-flight in db_executor, and a
clear that completed first would be overwritten by the late-applied
marker — recreating the exact stall this clear exists to remove. A write
that still has not settled by the cleanup deadline skips the clear: a
racy clear buys nothing the surviving marker does not already cost.

A marker write that already settled with an error is included: the EVAL
can have applied on the server while the client lost the response, so a
live ``deferred_until`` can survive a "failed" write with no replacement
enqueued behind it.

### `async _defer_sync_job_after_handler_budget_expiry(request: Request, attempt_state: Optional[dict] = None, *, terminal_cleanup: bool = False, deadline: Optional[float] = None) -> JSONResponse`

Ack a budget-expired attempt against a replacement scheduled past the
preserved run lock's TTL. Queue-level retries cannot outlive that lock, so
spending them now would exhaust the task on lock-held 409s; when no
replacement can be scheduled, the 409 fallback keeps the queue — not this
handler — owning the retry.

``terminal_cleanup=True`` is the terminal-job variant used after a strict
lock release could not be confirmed: the job is already terminal, so the
deferred-marker write is both unnecessary (no stale status poll can
terminalize a terminal job) and structurally impossible
(``update_sync_job`` refuses to mutate terminal states), and the
replacement's redelivery hits the terminal branch's retry-only cleanup
either way — the deferral schedules that one replacement directly. The
attempt-cap guard is bypassed exactly at its boundary for this variant:
the cap bounds whole-budget re-runs, while this replacement only
redelivers the terminal branch's cleanup.

``deadline`` optionally carries an existing absolute post-budget
deadline (the terminal recovery's), so replacement creation and the
cleanup drains it feeds through ``attempt_state`` share one wall instead
of stacking fresh allowances against the route cap.

### `async _release_expired_attempt_run_lock(attempt_state: dict, *, deadline: Optional[float] = None, strict: bool = False) -> bool`

Release an expired run lock after terminalization or a read-only preamble.

A terminal Redis transition is the pipeline's proven result: the
redelivery's terminal branch only retries exact-job cleanup and never
re-transcribes, so the preserved lock no longer protects anything this
attempt owns. Best-effort — a failed release keeps the lock until its TTL
and the redelivery defers against it, exactly the lease-loss path. The
optional deadline bounds the release to the remaining response headroom;
expiry skips it, again leaving the lock to its TTL.

Cohort warming has no in-flight pipeline/storage mutation. A confirmed
release also lets that preamble timeout retain its queue-owned 409.

``strict=True`` demands confirmed release before a queue retry: terminal
cleanup returns 500 and cohort-read expiry returns 409. If the lock stays
held until TTL, short-backoff retries burn the whole attempt contract
without reaching work or cleanup; a direct backfill slot can then stick
until its own TTL. Unconfirmed releases keep the preserved-lock deferral,
which acks and schedules one replacement past the lock's TTL.

### `async _run_sync_job_body(request: Request, task_retry_count: int, attempt_state: Optional[dict] = None)`

Run one Cloud Tasks attempt inside the in-request budget.

The budget anchors here, at handler entry, so payload parsing, lock
admission, staged-file downloads, and the pipeline share one deadline
instead of the pipeline budget starting only after pre-pipeline I/O. On
expiry the attempt is cancelled exactly like a lost lease: the run lock
and staged audio stay held, so a replacement attempt can never overlap an
executor leaf that cancellation cannot stop. Because that lock outlives
every queue-level retry, the attempt acks and schedules one delayed
replacement instead of returning a 409 that would burn the task's retry
budget against the preserved lock. An expiry before lock admission owns
nothing — no lock to outlive, no leaf to overlap — and keeps the
queue-owned 409 retry instead of that replacement delay. (Post-attempt
sequencer cleanup in the caller stays outside the budget on purpose: once
an attempt has produced its response, expiring there must not rewrite it.)

### `async _run_sync_job_attempt(request: Request, task_retry_count: int, attempt_state: dict)`

`@sync_attempt` `@with_batch_privacy_attempt`

Cloud Tasks handler: runs one sync job inside the request.

Auth is the Cloud Tasks OIDC token (verify_cloud_tasks_oidc), not Firebase.
Response semantics drive the queue: 2xx consumes the task, 409 while the
run-lock is held retries later, 500 retries with backoff.

Idempotency: a per-job Redis run-lock serializes concurrent deliveries;
terminal jobs are acked without re-running; segments completed by a prior
attempt are skipped via the processed-segment ledger inside the pipeline.

### `async _refuse_changed_playback_source(payload: dict, *, fingerprint: str | None = None)`

A replaced source cannot be repaired by retrying its old immutable key.

### `async _defer_merge_for_destructive_operation(payload: dict)`

Return a 200 'deferred' response after re-enqueueing, or None to keep the
caller's existing retry and final-attempt handling (deferrals exhausted, or
the re-enqueue itself failed).

### `async _record_demand_playback_outcome(request: Request, response) -> None`

### `async _handle_audio_merge_job(request: Request, task_retry_count: int)`

### `async _run_conversation_merge_job(payload: dict, task_retry_count: int)`
