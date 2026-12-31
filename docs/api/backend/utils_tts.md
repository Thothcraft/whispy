# `utils.tts`

<small>`utils/tts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/tts.py)</small>

Shared text-to-speech synthesis for mobile and desktop read-aloud routes.

Gemini 3.8 Flash-Lite TTS streams raw 24 kHz mono PCM. Released Omi clients
expect ``audio/mpeg``, so this module incrementally transcodes the provider
stream with FFmpeg instead of buffering a complete WAV response.

**`GEMINI_TTS_MODEL`** = `'gemini-3.8-flash-lite-tts'`

**`GEMINI_TTS_URL`** = `f'https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_TTS_MODEL}:streamGenerateContent?alt=sse'`

**`GEMINI_PCM_MIME_PREFIX`** = `'audio/l16'`

**`GEMINI_SAMPLE_RATE`** = `24000`

**`DEFAULT_GEMINI_VOICE`** = `DEFAULT_ASSISTANT_VOICE`

**`DEFAULT_GEMINI_STYLE`** = `'Clear, friendly, neutral assistant voice at a natural conversational pace; no dramatic emphasis.'`

**`_MOBILE_VOICE_MAP`** = `{'BAMYoBHLZM7lJgJAmFz0': 'Charon'}`

**`_DESKTOP_VOICE_MAP`** = `{'alloy': 'Schedar', 'ash': 'Charon', 'ballad': 'Sulafat', 'coral': 'Leda', 'echo': 'Iapetus', 'fable': 'Achird', 'nova'`


## class `TtsError(Exception)`

Base class for synthesis failures that routes translate to HTTP errors.

## class `TtsConfigurationError(TtsError)`

The selected TTS provider is not configured.

## class `TtsUnavailableError(TtsError)`

The provider or local transcoder could not be reached.

## class `TtsUpstreamError(TtsError)`

The provider rejected a request with an HTTP-shaped status.

### `__init__(self, status_code: int)`

## class `TtsResponseError(TtsError)`

The provider returned an invalid or empty audio stream.

## class `TtsRequestLog`

Emit one content-free observability record for a synthesis request.

Decorators: `dataclass(slots=True)`

- **`provider`** = `str`
- **`model`** = `str`
- **`chars`** = `int`
- **`started_at`** = `float`
- **`first_byte_at`** = `float | None`
- **`_finished`** = `bool`

### `mark_first_byte(self) -> None`

### `finish(self, outcome: str) -> None`

## Functions

### `get_tts_provider() -> TtsProvider`

Read the mutable rollback switch at request time.

### `map_gemini_voice(voice_id: str, client: TtsClient) -> str`

Map released provider-specific voices, defaulting unknown names safely.

### `build_gemini_request(*, text: str, voice: str, style: str | None = None) -> dict[str, Any]`

Build the GenerateContent TTS request without mixing style into text.

### `async transcode_pcm_to_mp3(pcm_chunks: AsyncIterator[bytes]) -> AsyncGenerator[bytes, None]`

Incrementally convert Gemini's signed 16-bit mono PCM to MP3.

### `async open_gemini_mp3_stream(*, text: str, voice_id: str, client: TtsClient, style: str | None = None) -> AsyncIterator[bytes]`

Open, validate, and prime a Gemini-to-MP3 stream before HTTP headers.

## Internal functions

### `async _iter_sse_json(response: httpx.Response) -> AsyncIterator[dict[str, Any]]`

### `_validate_pcm_mime_type(mime_type: object) -> None`

Accept Google's documented L16 spelling while pinning our FFmpeg input rate.

### `_normalize_upstream_status(value: object) -> int`

Keep provider-supplied SSE errors within valid HTTP error status bounds.

### `async _iter_gemini_pcm(response: httpx.Response) -> AsyncGenerator[bytes, None]`

### `async _feed_ffmpeg(process: asyncio.subprocess.Process, pcm_chunks: AsyncIterator[bytes]) -> None`

### `async _read_ffmpeg_stderr(process: asyncio.subprocess.Process) -> bytes`

### `async _stop_process(process: asyncio.subprocess.Process) -> None`

### `async _gemini_mp3_stream(response: httpx.Response, upstream_cm: object, semaphore: asyncio.Semaphore, metrics: TtsRequestLog) -> AsyncGenerator[bytes, None]`

### `async _prepend_chunk(first_chunk: bytes, remainder: AsyncGenerator[bytes, None]) -> AsyncIterator[bytes]`
