# `utils.analytics`

<small>`utils/analytics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/analytics.py)</small>

## class `_MetadataKwargs(TypedDict)` *(internal)*

- **`usage_metadata`** = `Mapping[str, Any]`

## Functions

### `billable_transcription_seconds(last_usage_record_timestamp: Optional[float], last_audio_received_time: Optional[float], current_time: float, last_audio_resume_time: Optional[float] = None, held_seconds: Optional[Callable[[float, float], float]] = None) -> int`

Listening seconds to bill since the last usage record, clamped to the last
audio byte actually received (#4700).

Client keepalive pings hold the /v4/listen socket open long after the device
stops sending audio; counting raw wall-clock time then accrues phantom
listening minutes for hours. No audio streamed also means no STT vendor cost,
so idle socket time must not be billed.

`last_audio_resume_time` floors the window start: flushes that fired while
no audio was arriving advance `last_usage_record_timestamp` through silence,
so the first flush after audio resumes would otherwise bill the silent gap
between that flush and the resume point (#15263).

`held_seconds(start, end)` returns the wall-clock part of the window whose
audio the STT cap held instead of transcribing; recovery meters it once.

### `billable_transcription_window_seconds(last_usage_record_timestamp: Optional[float], last_audio_received_time: Optional[float], current_time: float, last_audio_resume_time: Optional[float] = None, held_seconds: Optional[Callable[[float, float], float]] = None) -> float`

Unrounded exposure for leases; the hourly writer applies the same window's integer floor.

### `record_usage(uid: str, transcription_seconds: int = 0, words_transcribed: int = 0, insights_gained: int = 0, memories_created: int = 0, speech_seconds: int = 0, idempotency_key: Optional[str] = None, cost_usd: float | None = None, cost_status: str = 'missing', cost_exclusion: str | None = None, usage_metadata: Mapping[str, Any] | None = None, allowance_operation: Any = None)`

Record hourly usage without failing capture on an erasure-fence refusal.

### `record_sync_v1_usage(uid: str, **usage: Any)`

Sync v1's existing counters plus explicit managed-source provenance.

Provider acceptance and successful-segment speech are not available here;
the shadow projection is estimated and keeps that gap visible.
