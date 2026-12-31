# `utils.voice_duration_limiter`

<small>`utils/voice_duration_limiter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/voice_duration_limiter.py)</small>

Voice-message audio-duration budget enforcement.

Shared rolling 24h budget across all three voice-message STT endpoints
(/v2/voice-message/transcribe, /v2/voice-message/transcribe-stream,
/v2/voice-messages) to prevent unbounded Deepgram cost.

Design:
- Single Redis sorted set per UID with minute-granularity buckets.
- Atomic Lua script: prune stale entries → sum consumed → reject or record.
- Fail-open on Redis errors (consistent with existing rate limiting).
- Separate namespace from fair_use.py DG budget (different purpose/scope).
- WebSocket PTT sessions atomically reserve up to MAX_SESSION_DURATION_S at
  connect (force=2), then settle to actual duration at end (refund unused).
  Probe-only admission + force-record at end is unsafe under concurrency.

Constants:
- MAX_SESSION_DURATION_S: 120 seconds per request/session.
- DAILY_BUDGET_MS: 7,200,000 ms (2 hours) per rolling 24h window.

**`MAX_SESSION_DURATION_S`** = `120`

**`DAILY_BUDGET_MS`** = `7200000`

**`_WINDOW_S`** = `86400`

**`_CONSUME_LUA_SRC`** = `'\nlocal key       = KEYS[1]\nlocal now       = tonumber(ARGV[1])\nlocal window    = tonumber(ARGV[2])\nlocal budget    `


## Functions

### `try_consume_budget(uid: str, duration_ms: int) -> tuple[bool, int, int]`

Atomically try to consume duration_ms from the user's rolling 24h budget.

Args:
    uid: User ID.
    duration_ms: Duration to consume in milliseconds.

Returns:
    (allowed, used_ms, remaining_ms).
    On Redis error: (True, 0, DAILY_BUDGET_MS) — fail-open.

### `check_budget(uid: str) -> tuple[bool, int, int]`

Check remaining budget without consuming.

Returns:
    (has_budget, used_ms, remaining_ms).
    On Redis error: (True, 0, DAILY_BUDGET_MS) — fail-open.

### `try_reserve_session_budget(uid: str, max_ms: int) -> tuple[bool, int, int, int]`

Atomically reserve up to max_ms of remaining budget for a WS session.

Unlike try_consume_budget (all-or-nothing), this consumes min(max_ms, remaining)
when any budget remains, so two concurrent PTT streams cannot both admit the
same remaining slice.

Returns:
    (allowed, reserved_ms, used_ms, remaining_ms).
    On Redis error: (True, 0, 0, DAILY_BUDGET_MS) — fail-open (no reservation).

### `record_actual_duration(uid: str, duration_ms: int) -> bool`

Force-record a duration delta (positive charge or negative refund).

Used by settle_reserved_duration and by fail-open WS paths that never
reserved. force=1 always persists so overspend stays visible to later
requests; it is not a substitute for atomic admission.

Returns True on success, False on error (but still fail-open).

### `settle_reserved_duration(uid: str, reserved_ms: int, actual_ms: int) -> bool`

Reconcile a WS reservation with the audio actually accepted by the provider.

Charges only the delta: refunds unused reservation (negative force-record)
or force-records a rare excess past the reserved cap.

### `get_budget_status(uid: str) -> Dict[str, Any]`

Get the current budget status for a user.

Returns dict with: daily_limit_ms, used_ms, remaining_ms, exhausted.

### `compute_pcm_duration_ms(byte_length: int, sample_rate: int, channels: int) -> int`

Compute audio duration in milliseconds from PCM byte length.

PCM 16-bit: bytes = samples * channels * 2
duration_s = samples / sample_rate = bytes / (sample_rate * channels * 2)

### `compute_max_pcm_bytes(sample_rate: int, channels: int, max_duration_s: int = MAX_SESSION_DURATION_S) -> int`

Compute maximum PCM byte size for a given duration.

Returns the byte limit that corresponds to max_duration_s at the given format.

### `read_wav_duration_ms(file_path: str) -> int | None`

Read audio duration using PyAV (FFmpeg).

Returns duration in milliseconds, or None if the file cannot be read
or has an invalid/unsupported format.

## Internal functions

### `_budget_key(uid: str) -> str`
