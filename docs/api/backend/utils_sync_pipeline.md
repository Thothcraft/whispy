# `utils.sync.pipeline`

<small>`utils/sync/pipeline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/pipeline.py)</small>

Sync local-files pipeline: decode → VAD → fair-use → STT → conversation merge.

Extracted from routers/sync.py so the router stays thin and utils never imports routers.

**`_NON_ERROR_SEGMENT_OUTCOMES`** = `frozenset({TranscriptionOutcome.SUCCESS, TranscriptionOutcome.EXPECTED_SILENCE})`

**`_PARTIAL_RESULT_FENCED_CONVERSATION_IDS`** = `'fenced_conversation_ids'`

**`_RESPONSE_FENCED_CONVERSATION_IDS`** = `'_fenced_conversation_ids'`

**`_LINEAGE_RETRY_LANGUAGE`** = `'__stored_conversation_language__'`

**`_SYNC_FAILURE_REASON_CODES`** = `{'batch_artifact_missing', 'backfill_capacity', 'backfill_paced', 'destructive_operation_in_progress', 'stt_empty_unexpe`

**`_SYNC_ERROR_CODE_OUTCOMES`** = `{'stt_provider_configuration_error': TranscriptionOutcome.CONFIG_ERROR, 'stt_timeout': TranscriptionOutcome.TIMEOUT, 'st`

**`ORDERED_ASSIGNMENT_WAIT_SECONDS`** = `600`


## class `_OrderedTurnstile` *(internal)*

Serializes conversation assignment across parallel segment threads in timestamp order.

Segments are transcribed concurrently, but each must wait its (chronological) turn
before looking up / creating a conversation. Without this, timestamp-adjacent chunks
race get_closest_conversation_to_timestamps() before any of them has persisted a
conversation, so every chunk becomes its own conversation (#6551, #5747).

### `__init__(self, ordered_keys: List[str])`

### `wait_turn(self, key: str, timeout: float = ORDERED_ASSIGNMENT_WAIT_SECONDS) -> bool`

Block until every earlier key has completed. Returns False on timeout (fail-open).

### `complete(self, key: str)`

**Internal methods**

### `_advance(self)`

## Functions

### `async finalize_sync_job_superseded(*, job_id: str, run_lock_token: str | None, lane: str, provider: str, model: str) -> None`

Acknowledge a stale conversation processor without inviting a WAL retry.

A lifecycle fence means another generation owns the conversation, not that
audio decoding or the Cloud Task failed.  The released clients only
acknowledge ``completed`` sync jobs, so publish a zero-segment completed
result with an explicit bounded ``superseded`` outcome rather than a
retryable failure status.

### `finalize_sync_job_failure_now(*, job_id: str, uid: str, content_id: str | None, error_code: str, outcome: TranscriptionOutcome, provider: str, model: str, lane: str, reason_code: str | None = None, retry_after: int | None = None, run_lock_token: str | None = None, attempt_ref: str | None = None, failure_phase: str | None = None, failure_class: str | None = None, failure_subtype: str | None = None, failure_key: str | None = None, failure_fingerprint: str | None = None, failure_reason: SyncFailureReason = SyncFailureReason.NONE) -> Optional[Dict]`

Publish one truthful failure and then make its retry claim available.

This synchronous boundary is shared by async workers and the polling stale
reaper. A run-token owner fences the Redis terminal transition first; only
that winning owner may release the durable retry claim afterward.

### `retrieve_vad_segments(path: str, segmented_paths: set, errors: list = None, source_frame_map: dict | None = None, segment_source_maps: dict | None = None, segment_source_lock: threading.Lock | None = None, keep_short: bool = False, early_segment_times: dict[str, float] | None = None)`

`@sync_phase('decode_vad')`

### `build_person_embeddings_cache(uid: str) -> Dict[str, dict]`

### `identify_speakers_for_segments(transcript_segments: List['TranscriptSegment'], audio_bytes: Optional[bytes], person_embeddings_cache: Dict[str, dict], uid: str, language: Optional[str] = None, *, owner_reserved: bool = False) -> None`

`@sync_phase('speaker_id')`

### `process_segment(path: str, uid: str, response: dict, lock: threading.Lock, errors: list, source: ConversationSource = ConversationSource.omi, is_locked: bool = False, transcription_prefs: dict = None, person_embeddings_cache: dict = None, target_conversation_id: Optional[str] = None, turnstile: Optional[_OrderedTurnstile] = None, private_cloud_sync_enabled: bool = False, data_protection_level: Optional[str] = None, client_device_id: Optional[str] = None, client_platform: Optional[str] = None, sync_lane: str = SyncLane.FRESH.value, deferred_outcome: dict | None = None, geolocation: Optional[Geolocation] = None, speaker_scope: Optional[str] = None, job_id: str | None = None, segment_key: str | None = None, attempt_ref: str | None = None, source_position_map: tuple[dict, int] | None = None, lineage_binding: Optional[str] = None, lineage_eligible: bool = False, cap_recovery: bool = False, cap_content_id: str | None = None, cap_recovery_service: tuple[str, str | None, str] | None = None, cap_recovery_checkpoint: dict | None = None, cap_dispatch_lane: str = 'sync', redrive_mode: str | None = None, recording_session_id: str | None = None, capture_time_offset: float = 0.0, early_capture_offset: float = 0.0)`

`@with_size_attribution`

### `async run_full_pipeline_background_async(job_id: str, uid: str, raw_paths: list, source: ConversationSource, should_lock: bool, job_dir: str, target_conversation_id: str = None, geolocation: Optional[Geolocation] = None, task_mode: bool = False, client_device_id: Optional[str] = None, client_platform: Optional[str] = None, sync_lane: str = SyncLane.FRESH.value, content_id: Optional[str] = None, run_lock_token: Optional[str] = None, inline_run_lock_token: Optional[str] = None, content_run_bound: bool = False, ledger_fence_active: bool = True, capture_evidence_claims: dict[str, dict] | None = None, recording_session_id: Optional[str] = None, audio_start_seconds: Optional[float] = None, audio_end_seconds: Optional[float] = None, raw_capture_paths: Optional[list[str]] = None, redrive_mode: Optional[str] = None, capture_received_at: Optional[float] = None)`

`@sync_attempt` `@sync_snapshot_resolve_job` `@with_batch_privacy_attempt` `@allowance_operation('sync', live=False)`

Async coordinator for the full sync pipeline (decode → VAD → fair-use → STT → LLM).

Inline dispatch (task_mode=False): runs as a fire-and-forget asyncio task,
bounded by the per-instance pipeline semaphore; unexpected errors mark the
job failed (no retry exists).

Cloud Tasks dispatch (task_mode=True): runs inside the /v2/sync-jobs/run
request — Cloud Run's containerConcurrency is the concurrency bound, so no
semaphore; unexpected errors re-raise so the handler can reset the job for
a queue retry; segments that completed in a prior attempt are skipped via
the processed-segment ledger.

All blocking work is offloaded to thread pools via run_blocking(). The
coordinator itself holds zero thread pool slots — only leaf operations use
threads, and only for their actual duration.

### `async delete_staged_blobs_async(blob_paths: list[str], **custody: Any) -> int`

### `download_staged_files(blob_paths: list, *, bounded_backfill: bool = False) -> bool`

Bound backfill downloads and expansion before any decode allocation.

### `finalize_recovered_sync_segment(uid: str, response: dict, private: bool) -> None`

Use the same enrichment/audio finalization as ordinary sync intake.

### `cleanup_recovered_sync_files(paths: list[str]) -> None`

Coverage replay borrows the ordinary sync cleanup boundary.

## Internal functions

### `_whole_job_persistence_fingerprint(failed_segments: int, total_segments: int, fingerprints: list[str]) -> str | None`

### `_firestore_error_class(error: BaseException) -> str`

### `_firestore_doc_kind(error: BaseException) -> str`

Which document a Firestore rejection named, as one bounded token; never the path or ids.

The sync assignment boundary may refine ``conversation`` to ``donor``.

### `async _resolve_fair_use_soft_cap_plan(uid: str)`

Return the stored plan, falling back to the default soft-cap tier on read failure.

### `_bounded_sync_failure_reason(reason: str | None) -> str`

### `_sync_assignment_failure_subtype(error: object) -> str`

### `_record_sync_segment_outcome(outcome: TranscriptionOutcome, *, provider: str, model: str, lane: str, retryable: bool, job_id: str | None = None, segment_key: str | None = None, phase: str | None = None, exception: BaseException | str | None = None, attempt_ref: str | None = None) -> None`

Emit one fixed-shape event without audio, transcript, or user identity.

### `_record_sync_segment_failure(failure: TranscriptionFailure, *, model: str, lane: str, lock: threading.Lock, errors: list, record_metric: bool = True, job_id: str | None = None, segment_key: str | None = None, phase: str | None = None, exception: BaseException | str | None = None, attempt_ref: str | None = None) -> None`

### `_record_empty_segment_as_silence(*, provider: str, model: str, lane: str, deferred_outcome: dict | None, job_id: str | None = None, segment_key: str | None = None, attempt_ref: str | None = None) -> None`

Record a speech-free segment as a valid empty result, not a failure.

Records the outcome exactly as the success path does but appends nothing to
the job's error list, so a job whose every segment is speech-free finalizes
completed rather than failed and the client stops re-uploading it.

### `_set_deferred_segment_outcome(deferred_outcome: dict | None, *, outcome: TranscriptionOutcome, provider: str, model: str, retryable: bool, phase: str | None = None, exception_type: str | None = None, failure_subtype: str | None = None) -> None`

Keep v2 outcome data local until its durable checkpoint commits.

### `_deferred_segment_labels(deferred_outcome: dict, *, fallback_outcome: TranscriptionOutcome, fallback_provider: str, fallback_model: str, fallback_retryable: bool, fallback_phase: str, fallback_exception_type: str, fallback_failure_subtype: str = 'none') -> tuple[TranscriptionOutcome, str, str, bool, str, str, str]`

Read locally deferred values without widening telemetry labels.

### `_job_transcription_outcome(segment_errors: list[str]) -> TranscriptionOutcome`

### `_record_sync_job_outcome(outcome: TranscriptionOutcome, *, provider: str, model: str, lane: str, job_id: str | None = None, failure_reason: SyncFailureReason = SyncFailureReason.NONE) -> None`

### `async _record_sync_job_outcome_async(outcome: TranscriptionOutcome, *, provider: str, model: str, lane: str, job_id: str | None = None, failure_reason: SyncFailureReason = SyncFailureReason.NONE) -> None`

Keep Redis-backed job metric dedupe off the pipeline coordinator loop.

### `async _record_sync_segment_failure_async(failure: TranscriptionFailure, *, model: str, lane: str, lock: threading.Lock, errors: list, job_id: str | None = None, segment_key: str | None = None, phase: str | None = None, exception: BaseException | str | None = None, attempt_ref: str | None = None) -> None`

Record a coordinator-observed segment failure without blocking the loop.

### `_raise_sync_terminal_result(result: object) -> None`

Preserve lifecycle fences across ``asyncio.gather`` exception fan-in.

### `_update_sync_job_for_run(job_id: str, run_lock_token: str | None, updates: Dict) -> Dict | None`

### `_mark_job_processing_for_run(job_id: str, run_lock_token: str | None) -> Dict | None`

### `_finalize_sync_job_for_run(job_id: str, run_lock_token: str | None, result: Dict, *, attempt_ref: str | None = None, failure_phase: str | None = None, failure_class: str | None = None, failure_subtype: str | None = None) -> Dict | None`

### `_mark_job_failed_for_run(job_id: str, run_lock_token: str | None, error: str, *, reason_code: str | None = None, retry_after: int | None = None) -> Dict | None`

### `_add_processed_segment_for_run(job_id: str, run_lock_token: str | None, segment_path: str) -> None`

### `async _finalize_sync_job_failure(*, job_id: str, uid: str, content_id: str | None, error_code: str, outcome: TranscriptionOutcome, provider: str, model: str, lane: str, reason_code: str | None = None, retry_after: int | None = None, run_lock_token: str | None = None, attempt_ref: str | None = None, failure_phase: str | None = None, failure_class: str | None = None, failure_subtype: str | None = None, failure_key: str | None = None, failure_fingerprint: str | None = None, failure_reason: SyncFailureReason = SyncFailureReason.NONE) -> None`

Offload the atomic failure publication boundary to the DB executor.

### `_merge_and_cap_vad_segments(voice_segments: list) -> list`

### `_reprocess_conversation_after_update(uid: str, conversation_id: str, language: str, *, user_selected: bool = False)`

`@observe_sync_failures`

Reassess relevance and regenerate notes after sync appends.

### `_speaker_identity_dependencies() -> SpeakerIdentityDependencies`

### `_download_audio_bytes(url: str) -> Optional[bytes]`

`@sync_phase('gcs')`

Download audio from a signed URL. Returns WAV bytes or None on failure.

### `_assign_segment_speakers(uid: str, audio_bytes: bytes | None, words: Any, transcript_segments: list[TranscriptSegment], person_embeddings_cache: dict | None, *, timestamp: float, speech_offset: float, segment_end_timestamp: float, speaker_scope: Optional[str], owner_reserved: bool, model: str, language: Any, sync_lane: str) -> tuple[list[TranscriptSegment], float]`

Run the sync final pass or speaker identification; failures keep the input segments.

### `_reprocess_merged_conversations(uid: str, response: dict, on_fenced: Optional[Callable[[], None]] = None, *, user_selected: bool = False)`

Regenerate summary/structured data for conversations that gained segments this batch.

The merge path in process_segment only appends transcript segments; without this the
enriched fields (summary, structured, speakers) remain stale.  Fences are isolated
per conversation: a replaced/reopened conversation must not block siblings in the
same batch.

### `async _checkpoint_fenced_conversations_for_run(uid: str, response: dict, content_id: str | None, job_id: str, active_run_lock_token: str, active_run_lock_epoch: int | None)`

Persist a fence tombstone before the losing worker can finalize audio.

### `_wav_bytes_to_pcm16_16k(audio_bytes: Optional[bytes]) -> Optional[bytes]`

Decode WAV bytes to raw PCM16, 16 kHz mono — the format upload_audio_chunk
expects (it opus-encodes internally) and the audio merge is hardcoded to.

### `_store_intake_audio(uid: str, timestamp: float, audio_bytes: Optional[bytes], data_protection_level: str, survivors: list, transcript_segment_count: int, private_cloud_sync_enabled: bool, conversation_id: str, *, playback_start: Optional[float] = None, playback_clock_offset: float = 0.0) -> None`

### `_store_sync_audio_chunk(uid: str, conversation_id: str, timestamp: float, audio_bytes: Optional[bytes], data_protection_level: Optional[str], playback_start: Optional[float] = None)`

Reuse stable private-cloud chunk naming; audio storage remains best-effort.

### `_finalize_sync_audio_files(uid: str, response: dict)`

`@sync_phase('firestore')`

After all segments are assigned, build audio_files from the uploaded chunks and
persist them on each conversation — exactly as the realtime flush does — then warm the
playback artifact. Rebuild+replace is idempotent across retries (create_audio_files_from_chunks
always rebuilds from the full chunk listing).

### `_cleanup_files(file_paths: Iterable[str])`

Helper to clean up temporary files.

### `_record_capture_time_admission(outcome: SyncCaptureTimeReason, ahead_seconds: float = 0.0) -> None`

Count one capture-time admission disposition; log only the notable ones.

Plain acceptances are counter-only (per-file volume); skew and rejections
get a log line so the readback can count and sample both sides.

### `_retrieve_file_paths_v2(files: List[UploadFile], uid: str, job_id: str, *, probe_future: bool = False)`

Like retrieve_file_paths but uses a job-specific directory to avoid concurrency conflicts.

### `_get_sync_pipeline_semaphore(sync_lane: str = SyncLane.FRESH.value) -> asyncio.Semaphore`

Return a loop-scoped semaphore capping concurrent sync pipelines.

### `async _maintain_inline_run_lease(job_id: str, token: str, stop_event: asyncio.Event, lease_lost_event: asyncio.Event, owner_task: asyncio.Task[object] | None) -> None`

Renew an inline run lease without using job-state writes as a heartbeat.

### `async _load_sync_segment_context(uid: str) -> tuple[bool, str | None, dict]`

Read the user settings needed by the ordered segment worker phase.

### `async _record_restricted_sync_dg_usage(*, enabled: bool, uid: str, job_id: str, content_id: str | None, total_speech_seconds: float) -> None`

Meter post-STT Deepgram usage without complicating the coordinator flow.

### `async _run_sync_vad_phase(wav_paths: list, segmented_paths: set, source_frame_maps: dict | None = None, segment_source_maps: dict | None = None, early_segment_times: dict[str, float] | None = None) -> tuple[list[str], int]`

Finish all mutating VAD work before the coordinator advances or cleans up.

### `async _resolve_safety_wal_target(uid: str, stamped_target: Optional[str], recording_session_id: Optional[str], source: ConversationSource, client_device_id: Optional[str], should_lock: bool, audio_start_seconds: Optional[float], audio_end_seconds: Optional[float]) -> Optional[str]`

Use server recording proof over the phone's possibly stale local stamp.

### `_stage_files_to_gcs(paths: list)`

Upload raw .bin files to the syncing bucket (blob name = local path).

### `_delete_staged_blobs(blob_paths: list[str], **custody: Any) -> int`
