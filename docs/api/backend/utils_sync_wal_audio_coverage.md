# `utils.sync.wal_audio_coverage`

<small>`utils/sync/wal_audio_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/wal_audio_coverage.py)</small>

Apply source-frame coverage plans to decoded WAL WAV files.

Splits kept source-frame intervals into per-interval WAV derivatives inside a
unique subdirectory of the original file, never concatenating covered gaps.
Every derivative filename keeps the original phone-clock start plus its sample
offset so downstream VAD/STT naming and timestamps stay anchored, and every
derivative carries a rebased source_frame_map claim. Also owns the bounded
lineage-envelope lookup and per-batch orchestration for the consumer.

**`COVERAGE_DISCOVERY_SECONDS`** = `3600`


## Functions

### `frame_sample_offsets(frame_samples: Sequence[int]) -> Optional[list[int]]`

Cumulative decoded-sample offsets for each source frame, [0, ..., total].

### `apply_wal_audio_coverage(wav_path: str, claim: Mapping, frame_samples: Sequence[int], keep_intervals: Sequence[tuple[int, int]] | None, *, frame_map: Optional[Mapping] = None) -> Optional[dict]`

Materialize kept source-frame intervals of one decoded WAL file.

keep_intervals is the exact output of plan_unreceived_frames: absolute
source-frame half-open intervals over [claim.source_frame_start,
source_frame_start + len(frame_samples)). Returns None on any malformed
input or write failure so the caller keeps the original bytes, path, and
map untouched. All paths written are reported in generated_paths; on
failure they are removed before returning None.

### `apply_batch_wal_audio_coverage(uid: str, origin_id: str, *, source: Any, client_device_id: Optional[str], is_locked: bool, wav_paths: Sequence[str], source_frame_maps: Mapping, decoded_frames: Mapping, firestore_client: Any = None) -> dict`

Trim positively live-received frames from every mapped WAV in the batch.

Blocking: performs the bounded lineage read and filesystem work; call via an
executor. Returns a dict whose 'status' is 'applied' or 'abstained'; on
'applied' the caller replaces wav_paths/source_frame_maps with the returned
ones and cleans up 'retired_paths'. Any evidence failure abstains the whole
batch and returns the originals untouched.

### `build_sync_source_frame_maps(capture_evidence_claims: Optional[Mapping[str, dict]], wav_paths: Sequence[str], decoded_frames: Mapping[str, list[int]]) -> dict`

Anchor each decoded WAL WAV to original frame ordinals when S1 claims exist.

### `async apply_sync_wal_audio_coverage(uid: str, source: Any, should_lock: bool, client_device_id: Optional[str], recording_session_id: Optional[str], capture_evidence_claims: Optional[Mapping[str, dict]], wav_paths: list, decoded_frames: Mapping, *, run_blocking: Any, db_executor: Any, storage_executor: Any, cleanup_files: Any) -> tuple[list, dict, bool]`

Trim positively live-received WAL frames before VAD/STT.

Returns ``(wav_paths, source_frame_maps, suppressed_all)``. Without upload
signal or either gate the inputs come back untouched with no lookup and no
coverage log; a missing stored snapshot still costs the bounded lineage
lookup before retaining everything. Any coverage failure retains the
original audio and reports the shared fallback once.

## Internal functions

### `_is_int(value: object) -> bool`

### `_valid_capture_root(root: object) -> bool`

### `_remove_generated(paths: set) -> None`

### `_claim_valid(claim: Any) -> TypeGuard[dict]`

### `_format_timestamp(value: Decimal) -> str`

### `_result(status: str, wav_paths: list[str], frame_maps: dict, generated: set) -> dict`

### `_live_coverage_envelopes(uid: str, origin_id: str, *, started_before: datetime, finished_after: datetime, source: Any, client_device_id: Optional[str], is_locked: bool, firestore_client: Any = None) -> tuple[Optional[list[dict]], str]`

Validated live envelopes for one capture origin, or an abstention token.

Same bounded indexed lineage lookup as segment binding; only provenance-
compatible rows can donate their stored live capture_evidence snapshot.

### `_submit_orphan_cleanup(storage_executor: Any, cleanup_files: Any, coverage: Any) -> None`
