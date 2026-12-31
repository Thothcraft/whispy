# `utils.sync.merge_audio`

<small>`utils/sync/merge_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/merge_audio.py)</small>

Private-cloud audio backing for partial merge survivors (#4769).

When merge dedupe drops some lines but keeps others, full-WAV upload would
reintroduce duplicate private-cloud audio for the dropped ranges. Slice PCM to
each survivor's chunk-relative [start, end] so newly-appended lines keep
``segment present ⇒ chunk present`` without re-uploading already-represented audio.

**`_PCM16_16K_BYTES_PER_SEC`** = `16000 * 2`


## Functions

### `pcm16_16k_slice(pcm: bytes, start_s: float, end_s: float) -> bytes`

Return a sample-aligned PCM16 mono 16 kHz slice for [start_s, end_s).

### `store_partial_merge_survivor_audio(*, uid: str, conversation_id: str, file_timestamp: float, audio_bytes: Optional[bytes], data_protection_level: Optional[str], survivors: list, playback_clock_offset: float = 0.0) -> None`

Upload one private-cloud chunk per survivor range. Best-effort.

Call only when some incoming lines were dropped and at least one survived.
Survivors must still carry chunk-relative start/end and absolute timestamp
(before conversation-relative rewrite). ``playback_clock_offset`` is the
request-wide capture-skew offset; each survivor chunk persists its
server-clock playback start beside its raw capture-clock key.

### `store_sync_audio_chunk(uid: str, conversation_id: str, timestamp: float, audio_bytes: Optional[bytes], data_protection_level: Optional[str], *, playback_start: Optional[float] = None, decode_audio: Callable[[Optional[bytes]], Optional[bytes]] | None = None, upload_audio: Callable[..., str] | None = None) -> None`

Legacy best-effort full chunk persistence with stable replay naming.

``playback_start`` is the server-clock (skew-normalized) start persisted
beside the chunk for playback wall math; the blob key keeps the raw
capture-clock ``timestamp``.

### `store_intake_audio(uid: str, timestamp: float, audio_bytes: Optional[bytes], data_protection_level: str, survivors: list, transcript_segment_count: int, private_cloud_sync_enabled: bool, conversation_id: str, *, playback_start: Optional[float] = None, playback_clock_offset: float = 0.0, store_full: Callable[..., None] | None = None, store_partial: Callable[..., None] | None = None) -> None`

One shared legacy/batch full-vs-partial retained-audio policy.

The playback timing pair follows the retained audio: the full chunk gets
the caller's normalized ``playback_start``; survivor slices normalize
their own chunk timestamps against ``playback_clock_offset``.

## Internal functions

### `_wav_bytes_to_pcm16_16k(audio_bytes: Optional[bytes]) -> Optional[bytes]`
