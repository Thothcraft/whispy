# `utils.stt.vad`

<small>`utils/stt/vad.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/vad.py)</small>

**`HOSTED_VAD_CONNECT_TIMEOUT_SECONDS_ENV`** = `'HOSTED_VAD_CONNECT_TIMEOUT_SECONDS'`

**`HOSTED_VAD_READ_TIMEOUT_SECONDS_ENV`** = `'HOSTED_VAD_READ_TIMEOUT_SECONDS'`

**`VAD_CACHE_TTL_SECONDS_ENV`** = `'VAD_CACHE_TTL_SECONDS'`

**`DEFAULT_HOSTED_VAD_CONNECT_TIMEOUT_SECONDS`** = `3.0`

**`DEFAULT_HOSTED_VAD_READ_TIMEOUT_SECONDS`** = `30.0`

**`MAX_HOSTED_VAD_CONNECT_TIMEOUT_SECONDS`** = `30.0`

**`MAX_HOSTED_VAD_READ_TIMEOUT_SECONDS`** = `60.0`

**`DEFAULT_VAD_CACHE_TTL_SECONDS`** = `86400`

**`MIN_VAD_CACHE_TTL_SECONDS`** = `300`

**`MAX_VAD_CACHE_TTL_SECONDS`** = `86400`


## class `VADEmptyError(ValueError)`

The VAD found no speech segments in the audio.

## Functions

### `vad_is_empty(file_path: str, return_segments: Literal[True], cache: bool = False) -> List[Dict[str, Any]]`

`@overload`

### `vad_is_empty(file_path: str, return_segments: Literal[False] = False, cache: bool = False) -> bool`

`@overload`

### `vad_is_empty(file_path: str, return_segments: bool = False, cache: bool = False) -> Union[bool, List[Dict[str, Any]]]`

Uses hosted pyannote VAD (best quality) with local ONNX Silero fallback.

### `vad_is_empty_strict(file_path: str) -> bool`

Classify local audio silence while preserving decode/VAD failures.

This eligibility seam is for boundaries where an empty result is a terminal
semantic decision. Legacy ``vad_is_empty`` retains its fail-soft behavior.

### `linear16_pcm_is_silent(audio_bytes: bytes, *, sample_rate: int, channels: int) -> bool`

Make a strict local speech decision for raw signed 16-bit PCM.

This intentionally bypasses the hosted VAD: raw PCM is a request-boundary
eligibility decision and must never turn an unavailable external service
into a false "silence" result. Decode and inference failures remain typed
so callers can return a retryable/invalid failure instead.

### `async async_vad_is_empty(file_path: str, return_segments: Literal[True], cache: bool = False) -> List[Dict[str, Any]]`

`@overload`

### `async async_vad_is_empty(file_path: str, return_segments: Literal[False] = False, cache: bool = False) -> bool`

`@overload`

### `async async_vad_is_empty(file_path: str, return_segments: bool = False, cache: bool = False) -> Union[bool, List[Dict[str, Any]]]`

Async version of vad_is_empty using httpx.AsyncClient for hosted VAD.

### `apply_vad_for_speech_profile(file_path: str) -> None`

## Internal functions

### `_positive_timeout_seconds(env_name: str, default: float, maximum: float) -> float`

### `_hosted_vad_timeout_seconds() -> Tuple[float, float]`

Return bounded hosted-VAD connect/read deadlines from current env.

### `_vad_cache_ttl_seconds() -> int`

Return the current bounded sync-VAD cache TTL, preserving the 24h default.

### `_hosted_vad_httpx_timeout() -> httpx.Timeout`

### `_hosted_vad_fallback_reason(exc: BaseException) -> str`

### `_record_hosted_vad_fallback(exc: BaseException) -> None`

### `_run_file_vad(file_path: str, threshold: float = 0.5, *, raise_on_decode_error: bool = False) -> List[Dict[str, Any]]`

Process an entire audio file through Silero-VAD ONNX.

Reads the file, resamples to 16 kHz mono, and iterates 512-sample windows
with 64-sample context. Returns list of dicts: [{start, end, duration}, ...]

### `_read_file(path: str) -> bytes`
