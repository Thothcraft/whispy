# `utils.stt.soniox_batch`

<small>`utils/stt/soniox_batch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/soniox_batch.py)</small>

Single-submit Soniox async adapter for bounded, independent held recovery.

Serving awaits async HTTP/polling outside the shared sync executor. The private
operator CLI retains a synchronous entrypoint in its own process.
No SDK retries, public audio URLs, user identifiers, or disk audio copies.

**`BASE_URL`** = `'https://api.soniox.com/v1'`

**`MODEL`** = `SONIOX_HELD_RECOVERY_MODEL`

**`DEADLINE_SECONDS`** = `120`

**`MAX_HTTP_ATTEMPTS`** = `3`

**`DEFERRED_CLEANUP_PER_CALL`** = `3`

**`ERROR_KINDS`** = `frozenset({'error', 'refused', 'credit_refusal', 'rate_limited', 'error_5xx', 'timeout', 'invalid_response'})`


## class `SonioxBatchError(ValueError)`

Fixed message; ``kind`` is a closed class and ``submitted`` says a paid transcription exists.

The provider-STT failover stage reads both to type the attempt (unbilled refusals do not spend
the vendor). Bodies, audio and tokens never reach either field.

### `__init__(self, kind: str = 'error', *, submitted: bool = False, status_code: int | None = None)`

## Functions

### `request_retry_delay(error, method, path, attempt, remaining)`

Retry explicit transient refusals or safe reads, never an uncertain paid POST.

### `final_failure(error, submitted)`

### `resource_id(value)`

### `transcription_body(file_id, language, *, diarize = True)`

### `takeover_admitted(duration, max_seconds)`

A sealed operator take-over: above the runtime one-minute bound, up to the plan's scoped bound.

### `authorization(duration, *, second_chance = False, failover = False, takeover_max_seconds = None)`

### `transcript_words(payload, duration, *, mark_fallback = False)`

Join subword tokens, retaining their original capture-axis timestamps.

``mark_fallback`` flags every word ``speaker_fallback`` when any token lacked a
real vendor speaker, so a caller never treats the default label as diarization.

### `transcribe(audio, duration, *, language = None, second_chance = False, failover = False, diarize = True, retry_rate_limits = True, takeover_max_seconds = None, client_factory = httpx.Client, clock = time.monotonic, sleep = time.sleep)`

### `async transcribe_async(audio, duration, *, language = None, second_chance = False, failover = False, client = None, semaphore = None, clock = time.monotonic, sleep = asyncio.sleep, mark_fallback = False)`

Serving path: individual requests borrow a shared async HTTP permit only.

Failures are typed ``SonioxBatchError`` kinds; ``submitted`` is set once ``POST
/transcriptions`` left this process without a non-2xx answer (the paid step).

## Internal functions

### `_status_kind(status_code: int) -> str`

### `_typed(error: BaseException, submitted: bool) -> SonioxBatchError`

### `_cleanup_paths(transcription_id, file_id) -> list[str]`

### `_cleanup_failed(path: str, status_code: int | None) -> None`

### `_bounded_unit(duration)`
