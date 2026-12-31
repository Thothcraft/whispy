# `utils.sync.playback`

<small>`utils/sync/playback.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/playback.py)</small>

**`AUDIO_SAMPLE_RATE`** = `16000`

**`AUDIO_URLS_POLL_AFTER_MS`** = `3000`

**`SIGNED_AUDIO_HOST`** = `'storage.googleapis.com'`

**`_PCM_BYTES_PER_SECOND`** = `AUDIO_SAMPLE_RATE * 2`


## Functions

### `conversation_merge_fingerprint(conversation: dict[str, Any], *, demand: bool) -> str`

### `pcm_to_wav(pcm_data: bytes, sample_rate: int = 16000, channels: int = 1, sample_width: int = 2) -> bytes`

Convert raw PCM data to WAV format.

### `parse_range_header(range_header: str, file_size: int) -> tuple[int, int] | None`

Parse HTTP Range header and return (start, end) tuple.
Returns None if the range is invalid.

Example: "bytes=0-1023" -> (0, 1023)

### `precache_audio_file(uid: str, conversation_id: str, audio_file: dict[str, Any], fill_gaps: bool = True, caller: str = 'precache_endpoint') -> None`

Pre-cache a single audio file.

### `precache_audio_files(uid: str, conversation_id: str, audio_files: list[dict[str, Any]], *, playback_epoch: str | None = None) -> dict[str, Any]`

### `get_audio_signed_urls(uid: str, conversation_id: str, audio_files: list[dict[str, Any]], conversation: dict[str, Any] | None = None) -> dict[str, Any]`

### `download_audio_file_response(uid: str, conversation_id: str, audio_file_id: str, audio_file: dict[str, Any], request: Request, format: str, *, playback_epoch: str | None = None) -> Response`

### `build_playback_artifact(uid: str, conversation_id: str, timestamps: list[float], *, source_fingerprint: str | None = None) -> bytes`

Merge chunks (download -> decrypt -> decode -> gap-fill) and encode MP3 ~48kbps mono.

### `build_conversation_playback_artifact(uid: str, conversation_id: str, audio_files: list[dict], started_at_ts: float, *, strict_sources: bool = False) -> tuple[bytes, list[dict]]`

One dense CBR MP3 for the whole conversation + spans manifest.

Captured audio only: intra-part gaps (<90s) stay silence-filled exactly as
the per-part artifacts do (fill_gaps=True per part); the >90s inter-part
gaps are collapsed by concatenation. Each part becomes one span with
wall_offset relative to started_at_ts (TranscriptSegment.start basis).

Audio-timeline v2 parts are one contiguous run by construction — grouping
splits at any real gap or overlap larger than 1 ms — so one span per part
stays truthful; wall_offset and len keep the same projected chunk wall key
the released clients' strict seek already uses.

Parts whose chunks are all gone are skipped; raises FileNotFoundError only
if nothing is buildable. Parts are processed sequentially to bound memory.

## Internal functions

### `_has_recording_pieces(conversation: dict[str, Any] | None) -> bool`

### `_run_parallel_precache(uid: str, conversation_id: str, audio_files: list[dict[str, Any]], caller: str, error_label: str) -> None`

### `_conversation_audio_urls_entry(uid: str, conversation_id: str, audio_files: list[dict[str, Any]], conversation: dict[str, Any] | None) -> dict[str, Any]`

Conversation-level artifact entry for /urls.

Cached only when the doc stamp's fingerprint matches the current audio_files
AND the blob is servable; a mismatch (late chunks) or an expired blob (30-day
lifecycle) falls through to pending + re-enqueue under a fingerprint-named
task, making staleness self-healing.

### `_get_audio_urls_via_artifacts(uid: str, conversation_id: str, audio_files: list[dict[str, Any]], conversation: dict[str, Any] | None = None) -> dict[str, Any]`

Artifact-backed /urls: a pure metadata read that never merges in-request.

Cached = a playback MP3 artifact (or legacy unexpired WAV cache) exists.
Everything else is reported pending and enqueued as an audio-merge task
(named-task deduped); the app polls until cached.

### `_get_audio_urls_inline(uid: str, conversation_id: str, audio_files: list[dict[str, Any]]) -> dict[str, Any]`

### `_get_artifact_download_payload(uid: str, conversation_id: str, audio_file_id: str, audio_file: dict[str, Any], *, playback_epoch: str | None = None) -> tuple[bytes, str, str] | None`

### `_get_inline_download_payload(uid: str, conversation_id: str, audio_file_id: str, audio_file: dict[str, Any], format: str) -> tuple[bytes, str, str]`

### `_stream_audio_response(audio_data: bytes, content_type: str, extension: str, conversation_id: str, audio_file_id: str, range_header: str | None) -> Response`

### `_merge_playback_sources(uid: str, conversation_id: str, timestamps: list[float], selected: list[dict[str, Any]] | None) -> bytes`
