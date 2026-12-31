# `utils.capture.sync_coverage`

<small>`utils/capture/sync_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/sync_coverage.py)</small>

S1 adapters for WAL intake: trim before STT, record only after commit.

## Functions

### `legacy_audio_trim(uid)`

Energy/clock heuristics are retained only for the legacy serving path.

### `key_for_claim(claim: dict, device_id = None, recording_session_id = None) -> CaptureKey`

### `failed(check: str, error: Exception) -> None`

### `trim_maps(uid, paths, maps, *, device_id = None, recording_session_id = None, origin: CoverageOrigin = 'sync')`

Uses the S1 materializer without decoding, joining or inferring frames.

### `async apply_sync_coverage(uid, source, should_lock, client_device_id, recording_session_id, capture_evidence_claims, wav_paths, decoded_frames, cleanup_paths: set[str] | None = None, **dependencies)`

### `annotate_identity(incoming, device_id = None, recording_session_id = None)`

### `covering_target(uid, source_position_map, path, *, device_id = None, recording_session_id = None)`

A committed same-key owner is a binding hint, revalidated by assignment.

### `record_sync(uid, incoming, assigned, source_position_map, path, *, device_id = None, recording_session_id = None, survivors = None)`

### `held_segment(uid, path, meta)`

Recheck an old VAD hold before paying for its recovery transcription.
