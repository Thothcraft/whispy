# `utils.other.storage`

<small>`utils/other/storage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/storage.py)</small>

GCS object storage: capture audio chunks with semaphored fan-out, speech
profile samples, playback artifacts, and the per-user deletion sweep.

The owner-scoped write gate is the one boundary that keeps every write under its
owning user's prefix, and the local dev harness swaps in a filesystem adapter,
so deployed code must not assume real bucket semantics
(backend/utils/other/ARCHITECTURE.md).

**`_STORAGE_CHUNK_SEM`** = `threading.BoundedSemaphore(32)`

**`_PRECACHE_FILE_SEM`** = `threading.BoundedSemaphore(4)`

**`_CHUNK_WINDOW_SIZE`** = `8`

**`_RECENT_MERGE_WINDOW`** = `300`

**`_MERGE_TRACKER_MAX`** = `2000`

**`OPUS_SAMPLE_RATE`** = `audio_opus.OPUS_SAMPLE_RATE`

**`OPUS_CHANNELS`** = `audio_opus.OPUS_CHANNELS`

**`OPUS_FRAME_DURATION_MS`** = `audio_opus.OPUS_FRAME_DURATION_MS`

**`OPUS_FRAME_SIZE`** = `audio_opus.OPUS_FRAME_SIZE`

**`SYNCING_TEMPORAL_DELETE_DELAY_SECONDS`** = `480`

**`SPEAKER_EMBEDDING_CACHE_NAME`** = `'speaker-embeddings.v1.enc'`

**`OWNER_EVIDENCE_CACHE_NAME`** = `'speaker-embeddings.owner-evidence.v1.enc'`

**`PLAYBACK_ARTIFACT_PREFIX`** = `'playback'`

**`CONVERSATION_ARTIFACT_NAME`** = `'conversation'`

**`CONVERSATION_BUILD_FORMAT`** = `'dense-gap-collapse-spans-mp3-48k-16khz-v1'`

**`SCREEN_FRAME_SIGNED_URL_MINUTES`** = `60`

**`SCREEN_FRAME_MIN_REUSE_SECONDS`** = `15 * 60`


## Functions

### `get_private_cloud_sync_bucket() -> Any`

### `get_storage_chunk_semaphore() -> threading.BoundedSemaphore`

### `owner_storage_write_gate(uid: str, bucket: Any = None)`

`@contextmanager`

Fence one owner-scoped GCS mutation against account deletion.

The fence is checked after authorization/encoding but before the
upload/copy call: a write is refused while the account is being deleted
or a destructive operation owns the account gate. It takes no lock, so
concurrent uploads for one account never contend with each other; the
deletion side verifies its purges left nothing behind. Local/offline
providers and injected test buckets remain hermetic and do not need
Firestore authority.

### `delete_all_user_storage_objects(uid: str) -> int`

Purge every non-recordings configured GCS prefix owned by ``uid``.

The account deletion worker calls this while it owns the account-wide
destructive-operation gate. Prefix enumeration is intentionally broader
than Firestore's current ID inventories so playback, merge caches, stale
markers, and uploads from an in-flight request cannot survive the wipe.
``delete_all_conversation_recordings`` handles its dedicated bucket in the
same account-deletion phase, preserving its existing operational metric.

### `upload_profile_audio(file_path: str, uid: str) -> str`

### `get_user_has_speech_profile(uid: str) -> bool`

### `get_profile_audio_if_exists(uid: str, download: bool = True) -> Optional[str]`

### `delete_additional_profile_audio(uid: str, file_name: str) -> None`

### `get_additional_profile_recordings(uid: str, download: bool = False) -> List[str]`

### `delete_user_person_speech_sample(uid: str, person_id: str, file_name: str) -> None`

### `delete_user_person_speech_samples(uid: str, person_id: str) -> None`

### `upload_person_speech_sample_from_bytes(audio_bytes: bytes, uid: str, person_id: str, sample_rate: int = 16000) -> str`

Upload PCM audio bytes as WAV speech sample. Returns GCS path.

### `get_user_people_ids(uid: str) -> List[str]`

### `get_user_person_speech_samples(uid: str, person_id: str, download: bool = False) -> List[str]`

### `get_speech_sample_signed_urls(paths: List[str]) -> List[str]`

Generate signed URLs for speech samples given their GCS paths.
Uses the paths stored in Firestore instead of listing GCS blobs.

Args:
    paths: List of GCS paths (e.g., '{uid}/people_profiles/{person_id}/{filename}')

Returns:
    List of signed URLs

### `upload_postprocessing_audio(file_path: str) -> str`

### `delete_postprocessing_audio(file_path: str) -> None`

### `upload_sdcard_audio(file_path: str) -> str`

### `download_postprocessing_audio(file_path: str, destination_file_path: str) -> None`

### `upload_conversation_recording(file_path: str, uid: str, conversation_id: str) -> str`

### `get_conversation_recording_if_exists(uid: str, memory_id: str) -> Optional[str]`

### `delete_all_conversation_recordings(uid: str) -> int`

### `get_syncing_file_temporal_url(file_path: str)`

### `get_syncing_file_temporal_signed_url(file_path: str)`

`@sync_phase('gcs')`

### `delete_syncing_temporal_file(file_path: str)`

`@sync_phase('gcs')`

### `schedule_syncing_temporal_file_deletion(file_path: str, delay_seconds: float = SYNCING_TEMPORAL_DELETE_DELAY_SECONDS)`

Delete a temporal syncing blob once its signed-URL consumers are done.

One janitor thread + a due-time heap, instead of the previous per-file
time.sleep(480) that parked a storage_executor thread per blob (#7531).

### `upload_syncing_temporal_file(file_path: str)`

`@sync_phase('gcs')`

Stage a local file in the syncing bucket (blob name = local relative path).

### `download_syncing_temporal_file(file_path: str, *, max_bytes: int | None = None) -> bool`

`@sync_phase('gcs')`

Download a staged blob back to its local relative path.

Returns False when the blob no longer exists, for example after explicit
cleanup. Lifecycle policies are operator-managed; no expiry is assumed.

### `prefetch_syncing_temporal_file(file_path: str) -> StagedBytes | None`

Read a small immutable generation; never write job paths or cloud state.

### `upload_audio_chunk(chunk_data: bytes, uid: str, conversation_id: str, timestamp: float, data_protection_level: Optional[str] = None, playback_start: Optional[float] = None) -> str`

`@sync_phase('gcs')`

Upload an audio chunk to Google Cloud Storage with optional encryption.

Args:
    chunk_data: Raw audio bytes (PCM16)
    uid: User ID
    conversation_id: Conversation ID
    timestamp: Unix timestamp when chunk was recorded (raw capture clock)
    data_protection_level: Optional cached protection level. When provided,
        skips the per-chunk Firestore read. Falls back to DB read when None.
    playback_start: Optional server-clock (skew-normalized) start for
        playback wall math. Persisted beside the span metadata so a skewed
        capture's wall offsets stay truthful while the blob key keeps the
        raw capture-clock timestamp.

Returns:
    GCS path of the uploaded chunk

### `reconcile_audio_chunk_prefix(uid: str, conversation_id: str, timestamp: float, data: bytes, sample_rate: int, *, require_spans: bool = False) -> Tuple[int, List[str]]`

Compose the live storage I/O seams for ``reconcile_committed_prefix``.

Only span-bearing uploads reconcile; a spanless payload returns
``(0, [])`` before any bucket or listing I/O so the caller streams it
verbatim like the literal main uploader.

### `chunk_source_bucket(name: Optional[str]) -> Any`

Bucket holding a listed chunk: entries without a ``bucket`` key live in the private bucket.

### `upload_audio_chunks_batch(chunks: List[Dict[str, Any]], uid: str, conversation_id: str, data_protection_level: Optional[str] = None, *, sample_rate: Optional[int] = None, reconcile_prefix: bool = True) -> List[str]`

Upload multiple audio chunks to GCS in a single streaming write.

Concatenates all chunk data into one GCS object (1 write op instead of N).

Args:
    chunks: List of dicts with 'data' (bytes) and 'timestamp' (float).
        A v2 chunk may also carry 'span' ({'start', 'samples',
        'sample_rate'}): the authoritative start plus PCM sample count,
        persisted as blob metadata so coverage never has to be inferred
        from encoded blob size.
    uid: User ID.
    conversation_id: Conversation ID.
    data_protection_level: Optional cached protection level. When provided,
        skips the Firestore read. Falls back to DB read when None.
    sample_rate: PCM sample rate supplied by the caller (pusher). Kept as a
        caller/testing seam; the rate used for reconciliation is derived
        only from a chunk's own span, so spanless uploads never infer
        replay against legacy objects and are streamed verbatim —
        including an overwrite at the same filename key — exactly like
        main. It is never persisted.
    reconcile_prefix: When False, a span upload skips the replay-reconcile
        listing and writes create-only under its generation precondition.
        The caller may only pass False while it holds session-local proof
        that no replay can be pending (pusher's flushed-run ledger). The
        create-only write plus identical-content no-op still rejects
        divergent bytes, and a PreconditionFailed retry reconciles on the
        next loop iteration regardless of this flag.

Returns:
    List of GCS paths now holding the payload: already-committed prefix
    objects first, then the newly written tail object.

Raises:
    ValueError: a v2 upload collides with an existing blob whose content
        differs. The 3-decimal filename key must never overwrite differing
        bytes; an identical retry (same plaintext content) is an
        idempotent no-op. Identity is compared as a SHA-256 of the
        plaintext payload: the stored object for enhanced protection is
        ciphertext with a random nonce, so its bytes — and their length —
        can never prove or disprove a retry.

### `delete_audio_chunks(uid: str, conversation_id: str, timestamps: List[float]) -> None`

Delete audio chunks after they've been merged.

Handles both single-chunk blobs (per-timestamp lookup) and batch blobs
(listed and matched by start timestamp). Sweeps every chunk bucket: a
regional-cohort owner's batches live in BUCKET_AUDIO_DERIVED.

### `list_audio_chunks(uid: str, conversation_id: str, *, timeout: Optional[float] = None, retry: Any = None, deadline: Optional[float] = None, max_count: Optional[int] = None, source_identity: bool = False, require_archive: bool = False, include_raw: bool = False, include_archive: bool = True, client: Any = None, source_metadata: bool = False) -> List[Dict[str, Any]]`

List conversation chunks; ``include_archive=False`` selects encoded inventory only.
``require_archive``: a failed raw-archive listing raises.

Returns:
    List of dicts with chunk info: {'timestamp': float, 'path': str, 'size': int}

### `delete_conversation_audio_files(uid: str, conversation_id: str, *, merged_into: str | None = None) -> None`

Purge canonical and derived conversation objects, including old generations.

### `download_and_decode_chunk_blob(bucket: Any, path: str, uid: str, sample_rate: int, *, download_kwargs: Optional[Dict[str, Any]] = None, on_failure: Optional[Callable[[str], None]] = None) -> bytes | None`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

Download one stored chunk blob (single or batch) and decode/decrypt it by extension to PCM16.

### `download_audio_chunk_pcm(uid: str, path: str, sample_rate: int = 16000) -> bytes | None`

Bounded read of a single stored chunk for server coverage probes.

### `download_audio_chunks_and_merge(uid: str, conversation_id: str, timestamps: List[float], fill_gaps: bool = True, sample_rate: int = 16000, *, listed_chunks: Optional[List[Dict[str, Any]]] = None, chunk_loader: Optional[Callable[[str], bytes | None]] = None, strict_sources: bool = False) -> bytes`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

Merge selected timestamps with main's format priority and gap semantics.

Batch ranges resolve selected timestamps. A supplied listing avoids repeated
I/O; a supplied loader owns the shared semaphore and invocation budget.

### `get_cached_merged_audio_path(uid: str, conversation_id: str, audio_file_id: str) -> str`

Get the GCS path for a cached merged audio file.

### `get_or_create_merged_audio(uid: str, conversation_id: str, audio_file_id: str, timestamps: List[float], pcm_to_wav_func: Callable[[bytes], bytes], fill_gaps: bool = True, sample_rate: int = 16000, caller: str = 'unknown') -> tuple[bytes, bool]`

`@coalesce_rebuild` `@object_get_reader(Reader.PLAYBACK_MEDIA)`

Get merged audio from cache or create it.
Cached files are stored in GCS with 1-day TTL (via lifecycle policy).

Returns:
    Tuple of (audio_data_bytes, was_cached)

### `get_merged_audio_signed_url(uid: str, conversation_id: str, audio_file_id: str) -> str | None`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

Get a signed URL for cached merged audio if it exists and is valid.

Returns:
    Signed URL valid for 1 hour, or None if cache doesn't exist

### `delete_cached_merged_audio(uid: str, conversation_id: str) -> None`

Delete all cached merged audio for a conversation.

### `download_speaker_embedding_cache(uid: str, conversation_id: str) -> Optional[bytes]`

`@object_get_reader(Reader.SPEAKER_EVIDENCE)`

### `upload_speaker_embedding_cache(uid: str, conversation_id: str, data: bytes) -> None`

### `download_owner_evidence_cache(uid: str, conversation_id: str) -> Optional[bytes]`

`@object_get_reader(Reader.SPEAKER_EVIDENCE)`

### `upload_owner_evidence_cache(uid: str, conversation_id: str, data: bytes) -> None`

### `download_owner_prompt_embedding_cache(uid: str, conversation_id: str) -> Optional[bytes]`

`@object_get_reader(Reader.SPEAKER_EVIDENCE)`

### `upload_owner_prompt_embedding_cache(uid: str, conversation_id: str, data: bytes) -> None`

### `delete_owner_prompt_embedding_cache(uid: str, conversation_id: str) -> None`

### `get_playback_artifact_signed_url(uid: str, conversation_id: str, audio_file_id: str)`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

### `download_playback_artifact(uid: str, conversation_id: str, audio_file_id: str)`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

### `upload_playback_artifact(uid: str, conversation_id: str, audio_file_id: str, mp3_data: bytes) -> None`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

### `mark_playback_unavailable(uid: str, conversation_id: str, audio_file_id: str, reason: str) -> None`

Mark an audio file as unbuildable (e.g. source chunks gone).

Without this, /urls would report the file as pending forever and clients
would poll to exhaustion. The marker lives under playback/ so the 30-day
lifecycle rule grants even these a retry eventually.

### `is_playback_unavailable(uid: str, conversation_id: str, audio_file_id: str) -> bool`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

### `get_playback_failure_retry_epoch(uid: str, conversation_id: str, audio_file_id: str | None = None, *, fingerprint: str | None = None) -> str | None`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

Allow an accessed failed merge one new task per marker generation.

Permanent missing/empty/source-changed verdicts stay terminal. A failed
retry writes a fresh marker and waits another 15 minutes, rather than
creating a task on every client poll or waiting for the 30-day lifecycle.
No marker or audio object is deleted. The marker's GCS generation also
escapes Cloud Tasks' tombstone for the original task name.

### `enqueue_conversation_audio_merge(uid: str, conversation_id: str, audio_files: List[Dict[str, Any]], caller: str, *, playback_epoch: str | None = None) -> None`

Enqueue one audio-merge Cloud Task per audio file (named-task deduped).

Enqueue failures are swallowed: the file stays pending and the next /urls
poll re-enqueues it.

### `compute_audio_files_fingerprint(audio_files: List[Dict[str, Any]], *, origin: Any = None, source_identity: bool = False) -> str`

Content fingerprint of a conversation's audio_files (id + chunk count +
last chunk timestamp per part, order-insensitive). Stamped on the doc at
build time; a mismatch with the current audio_files means the artifact is
stale. Also embedded in the Cloud Tasks task name so rebuilds after late
chunks aren't swallowed by named-task dedup. For v2 files the validated
chunk_spans layout is part of the fingerprint, so a span change (not just
last-timestamp/count) invalidates a stamped artifact.

### `get_conversation_playback_signed_url(uid: str, conversation_id: str, fingerprint: str | None = None)`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

### `upload_conversation_playback_artifact(uid: str, conversation_id: str, mp3_data: bytes, fingerprint: str | None = None, *, spans = None) -> None`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

### `get_conversation_playback_manifest(uid: str, conversation_id: str, fingerprint: str)`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

### `mark_conversation_playback_unavailable(uid: str, conversation_id: str, fingerprint: str, reason: str) -> None`

Marker content carries the fingerprint it was written for: a marker for a
stale fingerprint is ignored on read (late chunks may fix a chunks_missing verdict).

### `get_conversation_playback_unavailable_fingerprint(uid: str, conversation_id: str) -> Optional[str]`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

### `enqueue_conversation_artifact_build(uid: str, conversation_id: str, fingerprint: str, caller: str, *, playback_epoch: str | None = None, recovery_epoch: str | None = None) -> None`

Enqueue the conversation-level artifact build (named-task deduped on the
fingerprint). Failures are swallowed: the next /urls poll re-enqueues.

### `download_legacy_merged_wav(uid: str, conversation_id: str, audio_file_id: str)`

`@object_get_reader(Reader.PLAYBACK_MEDIA)`

Download a legacy merged WAV cache blob directly — never merges.

Used by the artifact-backed download path so a cached blob missing
expires_at metadata can't fall through get_or_create_merged_audio into
the inline merge pipeline (Greptile P1 on #7872).

### `precache_conversation_audio(uid: str, conversation_id: str, audio_files: List[Dict[str, Any]], fill_gaps: bool = True, sample_rate: int = 16000) -> None`

`@coalesce_rebuild`

Pre-cache all audio files for a conversation in a background thread.

Args:
    uid: User ID
    conversation_id: Conversation ID
    audio_files: List of audio file dicts with 'id' and 'chunk_timestamps'
    fill_gaps: If True, insert silence between chunks to maintain time alignment. Default True.
    sample_rate: Audio sample rate in Hz (default 16000)

### `download_blob_bytes(bucket_name: str, path: str) -> bytes`

Download blob content as bytes from GCS.

Args:
    bucket_name: Name of the GCS bucket
    path: Path to the blob within the bucket

Returns:
    Blob content as bytes

Raises:
    NotFound: If the blob doesn't exist

### `delete_blob(bucket_name: str, path: str) -> bool`

Delete a blob from GCS.

Args:
    bucket_name: Name of the GCS bucket
    path: Path to the blob within the bucket

Returns:
    True if deleted, False if not found

### `download_speech_profile_bytes(path: str) -> bytes`

Download speech profile/sample audio from GCS.

Args:
    path: GCS path to the sample (e.g., '{uid}/people_profiles/{person_id}/{filename}.wav')

Returns:
    Audio bytes (WAV format)

Raises:
    NotFound: If the sample doesn't exist

### `delete_speech_profile_blob(path: str) -> bool`

Delete speech profile/sample from GCS.

Args:
    path: GCS path to the sample

Returns:
    True if deleted, False if not found

### `upload_app_logo(file_path: str, app_id: str)`

### `delete_app_logo(img_url: str)`

### `upload_app_thumbnail(file_path: str, thumbnail_id: str) -> str`

### `get_app_thumbnail_url(thumbnail_id: str) -> str`

### `upload_multi_chat_files(files_name: List[str], uid: str) -> Dict[str, str]`

Upload multiple files to Google Cloud Storage in the chat files bucket.

Args:
    files_name: List of file paths to upload
    uid: User ID to use as part of the storage path

Returns:
    dict: A dictionary mapping original filenames to their Google Cloud Storage URLs

### `get_desktop_update_signed_url(blob_path: str, expiration_hours: int = 1) -> str`

Generate a signed URL for a desktop update file (ZIP).

Args:
    blob_path: Path to the blob in GCS (e.g., "1.0.78+474-macos/1.0.78+474-macos.zip")
    expiration_hours: Hours until the URL expires (default: 1 hour)

Returns:
    Signed URL valid for the specified duration

### `configured_screen_frames_bucket() -> Optional[str]`

This environment's frame bucket; frame docs in the shared Firestore record theirs.

### `upload_screen_frame_blobs(uid: str, conversation_id: str, frame_id: str, jpeg_bytes: bytes, thumbnail_jpeg_bytes: bytes) -> None`

Write the canonical frame and its thumbnail. Writer-only — see module note above.

### `get_screen_frame_signed_url(uid: str, conversation_id: str, frame_id: str) -> Tuple[str, datetime.datetime]`

### `get_screen_frame_thumbnail_signed_url(uid: str, conversation_id: str, frame_id: str) -> Tuple[str, datetime.datetime]`

### `download_screen_frame_bytes(uid: str, conversation_id: str, frame_id: str, *, timeout: float) -> bytes`

Read one canonical frame from this environment's bucket, bounded by ``timeout`` seconds.

### `delete_screen_frame_blobs(uid: str, conversation_id: str, frame_id: str, *, bucket: Optional[str] = None) -> None`

Delete both GCS objects for a frame and their cached signed URLs.

A delete that leaves bytes in the bucket, or a still-live cached signed
URL, is a bug, not a partial success (contract §8) — so both object
deletes and both cache evictions happen here unconditionally, even if
one of the blobs was already missing.

### `screen_frame_object_paths(uid: str, conversation_id: str, frame_id: str) -> List[str]`

### `archive_capture_bytes(uid: str, raw: bytes, prefix: str, name: str, metadata: Dict[str, Any], *, data_protection_level: Optional[str] = None, manifest_identity: Optional[str] = None) -> str`

Shared canonical writer: plaintext identity, owner fencing, unchanged payload.

### `archive_record_wal_bytes(uid, conversation_id, raw, entry, protection)`

`@object_get_reader(Reader.SYNC_RECOVERY)`

Create-only original plus a verified generation-bound custody receipt.

A nonce generated on a retry is irrelevant: verify the stored ciphertext,
its checksum, and its decrypted plaintext, never the new encryption output.
This dedicated prefix is not a live PCM/frame manifest or provider input.

### `delete_record_wal_original(uid, receipt)`

### `archive_mobile_batch_raw_files(uid: str, paths: List[str], metadata: Optional[Dict[str, Any]] = None) -> List[str]`

Archive every admitted original before decode; preserve mobile prefix/format.

### `link_archive_captures(uid: str, paths: List[str], conversation_ids: List[str]) -> None`

Append completed sync-job linkage without rewriting canonical bytes.

### `get_canonical_audio_bucket() -> Any`

### `delete_privacy_conversation_audio(uid: str, conversation_id: str, *, source_ids: List[str] | None = None) -> None`

Only the explicit privacy endpoint may erase canonical conversation bytes.

## Internal functions

### `_get_storage_client() -> Any`

Return the GCS client lazily so importing this module never probes ADC/GCE metadata.

### `_blob_public_url(blob: Any, bucket_name: Optional[str], path: str) -> str`

Return the active provider URL while keeping lightweight fakes usable.

### `_uses_real_gcs_bucket(bucket: Any) -> bool`

Return whether ``bucket`` is a concrete GCS bucket, not a test double.

Storage unit tests inject lightweight bucket fakes. They represent the
local/offline provider and must not require Firestore authority. A real
google-cloud-storage bucket always comes from the SDK module, so production
writes still contend on the account gate even when no stage environment is
set.

### `_owner_uid_from_sync_path(file_path: str) -> Optional[str]`

Extract the owner from the only UID-scoped temporary-sync layout.

### `_delete_owner_bucket_prefix(bucket: Any, prefix: str, *, account_deletion_uid: str | None = None) -> int`

### `_get_speech_profiles_bucket(required: bool = False) -> Optional[Any]`

### `_write_prefetched_bytes(file_path: str, data: bytes, *, map_pressure: bool) -> None`

### `_download_blob_bounded(blob, file_path: str, max_bytes: int) -> None`

### `_backfill_chunk_metadata(blob, generation: int, wanted: Optional[dict]) -> None`

Patch this writer's metadata onto the verified generation of a chunk.

The patch is pinned to the generation whose bytes were proven identical:
a concurrent divergent overwrite fails the precondition instead of
receiving metadata describing bytes it does not hold. Best-effort by
design — a failed patch leaves the object exactly as this change's
baseline would have.

### `_stored_chunk_generation(blob, uid: str, protection_level: str, plain_payload: bytes) -> Optional[int]`

The generation whose bytes are exactly this plaintext rendition, else None.

Enhanced-protection objects are ciphertext with a random nonce, so identity
is decided on the decrypted plaintext digest. Any read failure is None:
uncertainty falls back to the writer's overwrite semantics, never to a
silent skip. The generation is pinned by reloading before the pinned read,
so the returned generation is the one the digest was verified against.

### `_chunk_bucket_names(primary: str) -> List[str]`

``primary`` first, then every other bucket a chunk path can live in.

### `_delete_audio_chunks_in(bucket: Any, uid: str, conversation_id: str, timestamps: List[float]) -> None`

### `_pcm_to_wav(pcm_data: bytes, sample_rate: int = 16000, channels: int = 1) -> bytes`

Convert PCM16 data to WAV format.

### `_speaker_embedding_cache_blob(uid: str, conversation_id: str)`

### `_owner_evidence_cache_blob(uid: str, conversation_id: str)`

### `_owner_prompt_embedding_cache_blob(uid: str, conversation_id: str)`

### `_playback_artifact_blob(uid: str, conversation_id: str, audio_file_id: str)`

### `_playback_unavailable_blob(uid: str, conversation_id: str, audio_file_id: str)`

### `_conversation_playback_blob(uid: str, conversation_id: str, fingerprint: str | None = None)`

### `_conversation_playback_unavailable_blob(uid: str, conversation_id: str)`

### `_get_signed_url(blob: Any, minutes: int) -> str`

### `_screen_frame_signed_url(blob: Any) -> Tuple[str, datetime.datetime]`

A signed URL and its TRUE expiry: a cache hit reports the cached signature's remaining life.

### `_screen_frame_blob_path(uid: str, conversation_id: str, frame_id: str) -> str`

### `_screen_frame_thumbnail_blob_path(uid: str, conversation_id: str, frame_id: str) -> str`

### `_require_screen_frames_bucket() -> str`
