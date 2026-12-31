# `utils.stt.modulate_batch`

<small>`utils/stt/modulate_batch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/modulate_batch.py)</small>

Velma batch transcription: the async client the provider stage awaits.

Velma batch has no job/poll/webhook mode (docs.modulate.ai: the transcript is the HTTP response),
so ``modulate_batch_async`` holds a socket for the transcription, never an executor thread. The
2xx body is parsed by ``utils.stt.pre_recorded.modulate_batch_words``, as the sync client does.

**`MODULATE_TIMEOUT`** = `httpx.Timeout(connect=10.0, read=300.0, write=30.0, pool=10.0)`

**`MODULATE_BATCH_URL`** = `'https://modulate-developer-apis.com/api/velma-2-stt-batch'`

**`MODULATE_BATCH_ERROR_KINDS`** = `frozenset({'error', 'breaker_open', 'credit_refusal', 'rate_limited', 'error_5xx', 'timeout', 'invalid_response'})`


## class `ModulateBatchError(RuntimeError)`

Fixed message; ``kind`` is closed and ``posted`` says the POST left this process.

Bodies, audio and keys never reach either field (the provider stage types attempts from them).

### `__init__(self, kind: str = 'error', *, posted: bool = False)`

## Functions

### `wav_duration_seconds(audio_bytes: bytes) -> float`

Header duration for WAV or recovery FLAC; unparseable audio is 0 seconds.

### `modulate_budget_refusal(status_code: int, body: str) -> bool`

True when Velma's batch answer is account-budget, not a transient error.

402 is credits regardless of wording; 429 is budget only when the body
carries a budget marker such as "insufficient credits" — the answer
Velma-2 gives when the account is out of credits (2026-10-22 outage: sync
jobs recorded it as a retryable upstream_error under provider=unknown).
The body is matched, never logged or labeled.

### `async modulate_batch_async(audio_bytes: bytes, *, language: Optional[str] = None, diarize: bool = True, client: Any = None, mark_fallback: bool = False, filename: str = 'audio.wav', content_type: str = 'audio/wav') -> Tuple[List[Dict[str, Any]], str]`

One Velma batch POST awaited on the event loop: no executor thread held, no client retry.

Velma batch has no job/poll/webhook mode (docs.modulate.ai: the transcript is the HTTP
response), so a call necessarily stays open for the transcription; awaiting it costs a socket,
not a thread, and instance time is shared by every concurrent call on the instance. Breaker
and burn accounting match ``modulate_prerecorded_from_bytes`` with ``attempts=2`` exactly.
